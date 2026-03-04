from shodan import Shodan
import socket

#Shodan API key
api = Shodan("lQNKkFHfMDWFzPyscHSHoHZQMFNjZ2hM")

domain = "example.com"
ip = socket.gethostbyname(domain)

host = api.host(ip)

print(host)
print("Ports:", host["ports"])

#VirusTotal
#AlienVault OTX
#AbuseIPDB  
#FB
#Twitter