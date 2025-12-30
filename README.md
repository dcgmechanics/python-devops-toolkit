# 🐍 Python DevOps & Cloud Automation Scripts

A curated collection of production-ready Python scripts for DevOps, cloud automation, log parsing, and system administration tasks. Perfect for SREs, DevOps engineers, and cloud architects.

---

## 📁 Repository Structure

```
├── api-cloud-automation/     # AWS boto3 & API automation scripts
├── big-three-modules/        # Essential Python modules (psutil, shutil, subprocess)
├── data-structure-example/   # Practical data structure usage
├── python-log-parser/        # Log parsing with regex
└── standard-code-snippets/   # Reusable code patterns
```

---

## 🚀 Quick Start

### Prerequisites

```bash
# Install required packages
pip install boto3 requests psutil
```

### AWS Configuration (for boto3 scripts)

```bash
# Configure AWS credentials
aws configure
# Or set environment variables
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=ap-south-1
```

---

## 📦 Module Breakdown

### 1. API & Cloud Automation (`api-cloud-automation/`)

| Script | Description |
|--------|-------------|
| `boto3_find_public_buckets.py` | Scans all S3 buckets for public access misconfigurations |
| `boto3_stop_dev_instances.py` | Stops EC2 instances tagged `Environment=Dev` (cost optimization) |
| `requests_find_inactive_users.py` | Identifies users inactive for 90+ days via API pagination |

**Key Features:**
- ✅ Pagination handling for large datasets
- ✅ Session-based connection pooling
- ✅ Proper error handling with AWS ClientError

```python
# Example: Stop all Dev instances in ap-south-1
from boto3_stop_dev_instances import stop_dev_instances
stop_dev_instances('ap-south-1')
```

---

### 2. Big Three Modules (`big-three-modules/`)

Essential Python modules every DevOps engineer should master:

| Script | Module | Use Case |
|--------|--------|----------|
| `psutil_kill_zombie_process.py` | `psutil` | Process management & termination |
| `shutil_disk_space.py` | `shutil` | Disk usage monitoring with alerts |
| `subprocess_kernel.py` | `subprocess` | Safe shell command execution |

**Best Practices Demonstrated:**
- `shell=False` for security (prevents injection attacks)
- `capture_output=True` for stdout/stderr handling
- Graceful error handling for `NoSuchProcess` / `AccessDenied`

```python
# Example: Check disk usage with 80% threshold
from shutil_disk_space import check_disk_usage
check_disk_usage(threshold=80)
```

---

### 3. Data Structure Example (`data-structure-example/`)

| Script | Description |
|--------|-------------|
| `sets_unowned_instances.py` | Find AWS instances not registered in CMDB using O(1) set lookups |

**Why Sets?**
- O(1) average lookup time vs O(n) for lists
- Critical for large-scale infrastructure audits
- Handles 100K+ records efficiently

```python
# Example output
Unowned Instances:
i-333 in us-west-1
```

---

### 4. Log Parsers (`python-log-parser/`)

| Script | Description |
|--------|-------------|
| `mysql_slow_log_parser.py` | Parse MySQL slow query logs with configurable threshold |
| `server_log_parser.py` | Analyze access logs, find top 500 error endpoints |

**Features:**
- Regex-based parsing with compiled patterns
- Multi-line SQL query support
- Counter-based aggregation for error analysis
- Memory-efficient line-by-line processing

```python
# Example: Find queries slower than 10 seconds
results = parse_slow_log_robust("mysql_slow.log", threshold=10.0)
for time, sql in results:
    print(f"Time: {time}s | SQL: {sql}")
```

**Sample Output:**
```
Time: 12.0s | SQL: SELECT * FROM orders WHERE status = 'pending';
Time: 45.12s | SQL: SELECT * FROM transactions WHERE created_at < '2022-01-01' ORDER BY id DESC;
```

---

### 5. Standard Code Snippets (`standard-code-snippets/`)

Production-ready patterns for common tasks:

| Script | Use Case |
|--------|----------|
| `analyze_logs.py` | Parse JSON logs, count errors by service |
| `get_recent_alerts.py` | Fetch alerts from API within last 24 hours |
| `get_unversioned_buckets.py` | Find S3 buckets without versioning enabled |

**Code Patterns:**
- `defaultdict` for safe aggregation
- ISO datetime parsing
- `response.raise_for_status()` for HTTP error handling

---

## 🛡️ Security Best Practices

All scripts follow security best practices:

- ✅ No hardcoded credentials (use environment variables or AWS IAM roles)
- ✅ `shell=False` in subprocess calls
- ✅ Input validation and error handling
- ✅ Connection timeouts for API calls
- ✅ Safe file handling with context managers (`with` statements)

---

## 📋 Sample Data Files

The `python-log-parser/` directory includes sample log files for testing:

| File | Description |
|------|-------------|
| `mysql_slow.log` | Sample MySQL slow query log |
| `server_access.log` | Sample Apache/Nginx access log |

---

## 🔧 Usage Examples

### Find Public S3 Buckets

```bash
python api-cloud-automation/boto3_find_public_buckets.py
```

**Output:**
```
Checking for public buckets...
[WARNING] Bucket my-bucket has relaxed public access settings.
[CRITICAL] Bucket legacy-bucket has NO public access block configured!
```

### Parse Server Access Logs

```bash
cd python-log-parser
python server_log_parser.py
```

**Output:**
```
Count      URL
------------------------------
5          /api/v1/reports
4          /api/v1/webhook/payment-gateway
1          /api/v1/webhook/stripe
```

### Check Disk Usage

```bash
python big-three-modules/shutil_disk_space.py
```

**Output:**
```
Disk Usage: 67.45%
```

---

## 📚 Learning Resources

- [Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [Python psutil](https://psutil.readthedocs.io/)
- [regex-log-parser PyPI](https://pypi.org/project/regex-log-parser/)

---

## 🤝 Contributing

Feel free to submit issues and pull requests for:
- New automation scripts
- Bug fixes
- Documentation improvements

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**dcgmechanics**

- GitHub: [@dcgmechanics](https://github.com/dcgmechanics)

---

⭐ **Star this repo if you find it useful!**

