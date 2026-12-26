"""Probe: boto3 behaviour across eras (offline, fake credentials).

No network: Stubber intercepts calls, param validation happens before
sending, and the DynamoDB type serializer is pure local code.
"""
import os
from decimal import Decimal

os.environ["AWS_ACCESS_KEY_ID"] = "AKIAPROBEFAKE000000"
os.environ["AWS_SECRET_ACCESS_KEY"] = "probe-secret-key-not-real"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"
os.environ["AWS_EC2_METADATA_DISABLED"] = "true"

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError, ParamValidationError
from botocore.stub import Stubber
from boto3.dynamodb.types import TypeDeserializer, TypeSerializer

session = boto3.session.Session(region_name="us-east-1")
s3 = session.client("s3")

# 1. endpoint + service model surface
print("s3 endpoint:", s3.meta.endpoint_url)
print("s3 service name:", s3.meta.service_model.service_name)
print("available has s3/dynamodb:", "s3" in session.get_available_services(),
      "dynamodb" in session.get_available_services())
regions = session.get_available_regions("s3")
print("s3 regions has us-east-1/eu-west-1:", "us-east-1" in regions, "eu-west-1" in regions)

# 2. param validation error paths (offline, before any request)
try:
    s3.put_object(Bucket=123, Key="k", Body=b"x")
except Exception as e:
    print("param type error:", type(e).__name__, str(e).replace("\n", " | ")[:160])
try:
    s3.put_object(Bucket="b", Key="k", Nonsense=1)
except ParamValidationError as e:
    print("param unknown error:", str(e).replace("\n", " | ")[:160])

# 3. stubbed success + error response parsing
stubber = Stubber(s3)
stubber.add_response(
    "get_object",
    {"Body": __import__("io").BytesIO(b"hello"), "ContentLength": 5, "ContentType": "text/plain"},
    {"Bucket": "b", "Key": "k"},
)
stubber.add_client_error(
    "head_bucket", http_status_code=404, service_error_code="404",
    service_message="Not Found", expected_params={"Bucket": "nope"},
)
stubber.activate()
obj = s3.get_object(Bucket="b", Key="k")
print("stubbed get:", obj["ContentLength"], obj["ContentType"], obj["Body"].read())
try:
    s3.head_bucket(Bucket="nope")
except ClientError as e:
    err = e.response["Error"]
    print("client error:", err["Code"], err["Message"],
          "status:", e.response["ResponseMetadata"]["HTTPStatusCode"])
    print("client error str:", str(e))
stubber.deactivate()

# 4. DynamoDB type serializer (pure local, classic drift surface)
ser, deser = TypeSerializer(), TypeDeserializer()
for label, value in [
    ("str", "hello"), ("int", 42), ("decimal", Decimal("1.50")),
    ("bool", True), ("none", None), ("list", [1, "a"]),
    ("map", {"a": 1}), ("strset", {"x", "y"}), ("binary", b"\x00\xff"),
]:
    encoded = ser.serialize(value)
    # sets are unordered in the wire form; sort for determinism
    if "SS" in encoded:
        encoded = {"SS": sorted(encoded["SS"])}
    print("ddb serialize", label, encoded)
print("ddb deserialize N:", deser.deserialize({"N": "42"}), type(deser.deserialize({"N": "42"})).__name__)
try:
    ser.serialize(1.5)
except Exception as e:
    print("ddb float error:", type(e).__name__, str(e)[:120])

# 5. config defaults
cfg = Config()
print("config retries:", cfg.retries)
print("config connect/read timeout:", cfg.connect_timeout, cfg.read_timeout)

# 6. resource layer offline
resource = session.resource("s3")
bucket = resource.Bucket("my-bucket")
print("resource bucket:", bucket.name, type(bucket).__name__)
