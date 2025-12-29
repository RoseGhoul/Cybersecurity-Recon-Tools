#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Shodan Search Tool
Safely queries Shodan API using environment variables for API key
"""

import shodan
import os
import sys

def get_api_key():
    """Retrieve API key from environment variable"""
    api_key = os.getenv('SHODAN_API_KEY')
    if not api_key:
        print("[!] Error: SHODAN_API_KEY environment variable not set")
        print("[i] Set it with: export SHODAN_API_KEY='your-key-here'")
        sys.exit(1)
    return api_key

def query_shodan(query):
    """
    Query Shodan API for devices/services
    
    Args:
        query (str): Shodan search query (e.g., "org:Google LLC")
        
    Returns:
        dict: Dictionary of hosts with their ports
    """
    api_key = get_api_key()
    api = shodan.Shodan(api_key)
    hosts = {}
    
    try:
        print(f"[+] Searching Shodan: {query}")
        results = api.search(query)
        print(f"[+] Found {results['total']} results")
        
        for service in results["matches"]:
            ip = service["ip_str"]
            port = service["port"]
            
            if ip in hosts:
                hosts[ip]["ports"].append(port)
            else:
                hosts[ip] = {
                    "ports": [port],
                    "org": service.get("org", "Unknown"),
                    "os": service.get("os", "Unknown")
                }
        
        return hosts
        
    except shodan.APIError as e:
        print(f"[!] Shodan API Error: {e}")
        return {}
    except Exception as e:
        print(f"[!] Error: {e}")
        return {}

def display_results(hosts):
    """Pretty print the results"""
    if not hosts:
        print("[-] No results found")
        return
    
    print("\n" + "="*60)
    print("SHODAN SEARCH RESULTS")
    print("="*60)
    
    for ip, info in hosts.items():
        print(f"\n[+] IP: {ip}")
        print(f"    Organization: {info.get('org', 'Unknown')}")
        print(f"    OS: {info.get('os', 'Unknown')}")
        print(f"    Ports: {', '.join(map(str, info['ports']))}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    # Example usage
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        print("Usage: python shodan_search.py <search query>")
        print("Example: python shodan_search.py 'org:Google LLC'")
        sys.exit(1)
    
    results = query_shodan(query)
    display_results(results)
