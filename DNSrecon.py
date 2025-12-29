# -*- coding: utf-8 -*-
"""
Created on Thu Jul  3 23:42:00 2025

@author: HARSH
"""

import dns
import dns.resolver
import socket

host={}

with open("subdomains.txt") as txt:
    dic=txt.read().splitlines()
    print(dic)
    
def revdns(ip):
    try:
        h=socket.gethostbyaddr(ip)
        hostnames=[h[0]]+h[1]
        return hostnames
    except:
        return

def checking_domain(dom,sub):
    try:
        result=dns.resolver.resolve(sub+dom)
        if result:
            for a in result:
                ip=a.to_text()
                hostnames=revdns(ip)
                for hostname in hostnames:
                    if hostname.endswith(dom):
                        s=hostname.rstrip(dom)
                        if s not in dic:
                            dic.append(s)
                
                if sub in host:
                    host[sub].append(ip)
                
                else:
                    host[sub]=[ip]
                
                
                    
    except:
        return         

def domain(dom,dic):
    for sub in dic:
        checking_domain(dom,sub)



dom=".google.com"
domain(dom,dic)
print(host)