# Cybersecurity Reconnaissance Tools

A collection of Python-based reconnaissance tools for network and DNS enumeration.

## 🛠️ Tools

### 1. DNSrecon.py
DNS reconnaissance tool that performs subdomain enumeration and reverse DNS lookups.

**Features:**
- Subdomain enumeration from wordlist
- Reverse DNS lookups
- IP address resolution
- Automatic recursive discovery of new subdomains

**Usage:**
```bash
python DNSrecon.py
```

**Requirements:**
```bash
pip install dnspython
```

### 2. Shodan Search Tool
Query Shodan API for organization and device information.

**Features:**
- Search devices by organization
- Port enumeration
- Service discovery

**Usage:**
```bash
# Set your API key in environment variable
export SHODAN_API_KEY="your-api-key-here"
python shodan_search.py
```

**Requirements:**
```bash
pip install shodan
```

## 📋 Prerequisites

- Python 3.7+
- Valid API keys (Shodan)
- Internet connection

## ⚠️ Legal Disclaimer

**IMPORTANT**: These tools are for **educational and authorized security testing only**.

- Only scan domains and networks you own or have explicit written permission to test
- Unauthorized reconnaissance may be illegal in your jurisdiction
- Always comply with applicable laws and regulations
- Respect rate limits and terms of service of APIs

## 🔒 Security Best Practices

1. **Never hardcode API keys** - Use environment variables:
   ```python
   import os
   api_key = os.getenv('SHODAN_API_KEY')
   ```

2. **Use wordlists responsibly** - Keep subdomain lists reasonable in size

3. **Rate limiting** - Implement delays between requests to avoid abuse

## 📁 Files

- `DNSrecon.py` - DNS reconnaissance tool
- `subdomains.txt` - Subdomain wordlist (not included in repo)
- `shodan_search.py` - Shodan API search tool

## 🚀 Getting Started

1. Clone this repository
2. Install requirements: `pip install dnspython shodan`
3. Set up your API keys as environment variables
4. Create your own `subdomains.txt` wordlist or download one
5. Run the tools with appropriate permissions

## 📝 Example Wordlists

Common subdomain wordlists:
- [SecLists](https://github.com/danielmiessler/SecLists)
- [DNS Recon Wordlist](https://github.com/rbsec/dnscan)

## 🤝 Contributing

Feel free to submit issues or pull requests for improvements!

## 📄 License

MIT License - Use responsibly for educational purposes only

## 👤 Author

HARSH - Cybersecurity Student

---

**Remember**: With great power comes great responsibility. Use these tools ethically!
