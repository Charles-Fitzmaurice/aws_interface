import boto3  # the AWS SDK for Python

# Create a session; with no arguments, boto3 uses your default settings
def get_session(profile: str | None = None, region: str | None = None) -> boto3.Session:
    # Return a session for the chosen AWS profile and region
    return boto3.Session(profile_name=profile, region_name=region)
