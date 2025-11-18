from b2sdk.v2 import InMemoryAccountInfo, B2Api

def upload_to_b2(local_file, filename, bucket, key, secret):
    info=InMemoryAccountInfo()
    api=B2Api(info)
    api.authorize_account("production", key, secret)
    b=api.get_bucket_by_name(bucket)
    up=b.upload_local_file(local_file=local_file,file_name=filename)
    return up.download_url
