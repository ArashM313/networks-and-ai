"""One fresh HTTP request to the IPv4 loopback lab. No cached responses."""
import http.client,sys
if len(sys.argv)!=2 or sys.argv[1] not in ('/index.html','/missing.html','/'):
 raise SystemExit('Use one path: /index.html, /missing.html or /')
c=http.client.HTTPConnection('127.0.0.1',8000,timeout=4)
try:
 c.request('GET',sys.argv[1])
 response=c.getresponse()
 print('GET',sys.argv[1],'HTTP/1.1')
 print('HTTP/'+str(response.version//10)+'.'+str(response.version%10),response.status,response.reason)
 print('Content-Type:',response.getheader('Content-Type'))
 print('Content-Length:',response.getheader('Content-Length'))
 print(response.read().decode('utf-8','replace'))
except OSError as error:print(type(error).__name__,error)
finally:c.close()
