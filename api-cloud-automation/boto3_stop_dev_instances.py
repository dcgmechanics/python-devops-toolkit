import boto3
from botocore.exceptions import ClientError

def stop_dev_instances(region):
    ec2 = boto3.client('ec2', region_name=region)
    
    # Filter for instances that are:
    # 1. Tagged Environment=Dev
    # 2. Currently 'running'
    filters = [
        {'Name': 'tag:Environment', 'Values': ['Dev']},
        {'Name': 'instance-state-name', 'Values': ['running']}
    ]
    
    instance_ids_to_stop = []

    try:
        # USE PAGINATOR! (Crucial for large scale automation)
        # If you just use ec2.describe_instances(), you might miss instances > 50
        paginator = ec2.get_paginator('describe_instances')
        page_iterator = paginator.paginate(Filters=filters)

        for page in page_iterator:
            for reservation in page['Reservations']:
                for instance in reservation['Instances']:
                    instance_id = instance['InstanceId']
                    instance_ids_to_stop.append(instance_id)
                    print(f"Found running Dev instance: {instance_id}")

        # Batch Action (More efficient than looping one by one)
        if instance_ids_to_stop:
            print(f"Stopping {len(instance_ids_to_stop)} instances...")
            ec2.stop_instances(InstanceIds=instance_ids_to_stop)
            print("Stop signal sent.")
        else:
            print("No running Dev instances found.")

    except ClientError as e:
        print(f"AWS Error: {e}")

# Usage
# stop_dev_instances('ap-south-1')