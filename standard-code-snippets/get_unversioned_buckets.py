import boto3

def get_unversioned_buckets():
    s3 = boto3.client('s3')
    unversioned = []
    
    try:
        # List all buckets
        response = s3.list_buckets()
        
        for bucket in response['Buckets']:
            name = bucket['Name']
            try:
                # Check versioning status
                versioning = s3.get_bucket_versioning(Bucket=name)
                status = versioning.get('Status')
                
                if status != 'Enabled':
                    unversioned.append(name)
            except Exception as e:
                print(f"Could not check bucket {name}: {e}")
                
        return unversioned
    except Exception as e:
        print(f"AWS Error: {e}")
        return []

if __name__ == "__main__":
    unversioned = get_unversioned_buckets()
    print(unversioned)