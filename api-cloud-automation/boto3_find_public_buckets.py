import boto3

def find_public_buckets():
    s3 = boto3.client('s3')
    
    try:
        response = s3.list_buckets()
        
        print("Checking for public buckets...")
        for bucket in response['Buckets']:
            b_name = bucket['Name']
            
            try:
                # Check Public Access Block
                pab = s3.get_public_access_block(Bucket=b_name)
                conf = pab['PublicAccessBlockConfiguration']
                
                # If any of these are False, it *might* be public
                if not (conf['BlockPublicAcls'] and conf['BlockPublicPolicy'] and 
                        conf['IgnorePublicAcls'] and conf['RestrictPublicBuckets']):
                    print(f"[WARNING] Bucket {b_name} has relaxed public access settings.")
                    
            except s3.exceptions.ClientError as e:
                # If no configuration exists, it throws a 404 (NoSuchPublicAccessBlockConfiguration)
                # In older AWS accounts, this usually means it's OPEN.
                if e.response['Error']['Code'] == 'NoSuchPublicAccessBlockConfiguration':
                    print(f"[CRITICAL] Bucket {b_name} has NO public access block configured!")
                    
    except Exception as e:
        print(f"Error listing buckets: {e}")

if __name__ == "__main__":
    find_public_buckets()