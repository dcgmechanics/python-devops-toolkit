import csv

def find_unowned_instances(aws_file, cmdb_file):
    # 1. Load CMDB IDs into a set for fast lookup
    registered_ids = set()
    
    try:
        with open(cmdb_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                registered_ids.add(row['InstanceID'])
    except FileNotFoundError:
        print("CMDB file missing!")
        return

    # 2. Check AWS instances against the set
    unowned_instances = []
    
    try:
        with open(aws_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                aws_id = row['InstanceID']
                
                # O(1) lookup time
                if aws_id not in registered_ids:
                    unowned_instances.append(row)
                    
    except FileNotFoundError:
        print("AWS file missing!")
        return

    return unowned_instances

# --- Mock Data Creation (For Practice) ---
# Create dummy csv files to test logic
with open('cmdb.csv', 'w') as f:
    f.write("InstanceID,Owner\ni-111,TeamA\ni-222,TeamB\n")

with open('aws.csv', 'w') as f:
    f.write("InstanceID,Region\ni-111,us-east-1\ni-333,us-west-1\ni-222,us-east-1\n")

# Run
rogue = find_unowned_instances('aws.csv', 'cmdb.csv')
print("Unowned Instances:")
for r in rogue:
    print(f"{r['InstanceID']} in {r['Region']}")
# Expected Output: i-333 in us-west-1