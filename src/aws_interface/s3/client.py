from ..session import get_session  # import the shared session helper from one level up


class S3Client:  # groups the S3 operations together
    def __init__(self, bucket: str, client=None):  # runs when you create an S3Client
        self.bucket = bucket  # remember which bucket to work in
        self._s3 = client or get_session().client("s3")  # use the given client, or make one

    def read(self, key: str) -> bytes:  # read a file; the key is its path in the bucket
        response = self._s3.get_object(Bucket=self.bucket, Key=key)  # request the object from S3
        return response["Body"].read()  # return its contents as bytes

    def write(self, key: str, data: bytes) -> None:  # create or overwrite a file
        self._s3.put_object(Bucket=self.bucket, Key=key, Body=data)  # upload the data

    def create_folder(self, path: str) -> None:  # create a "folder"
        # S3 has no real folders, so write an empty object ending in "/"
        self.write(path.strip("/") + "/", b"")  # tidy the slashes, then upload nothing
