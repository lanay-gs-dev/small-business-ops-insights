import io,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import server
class Socket:
    def __init__(self,data):self.input=io.BytesIO(data);self.output=bytearray()
    def makefile(self,*a):return self.input
    def sendall(self,data):self.output.extend(data)
def request(method,path,data=None):
    body=json.dumps(data).encode() if data else b''
    sock=Socket(f'{method} {path} HTTP/1.0\r\nContent-Type: application/json\r\nContent-Length: {len(body)}\r\n\r\n'.encode()+body)
    server.Handler(sock,('127.0.0.1',1),None)
    header,body=bytes(sock.output).split(b'\r\n\r\n',1)
    return int(header.split()[1]),body
class HandlerTests(unittest.TestCase):
    def test_report_queue_review(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'data/sample').mkdir(parents=True)
            (root/'data/sample/customer_activity_sample.csv').write_text((server.ROOT/'data/sample/customer_activity_sample.csv').read_text())
            with patch.object(server,'ROOT',root):
                self.assertEqual(request('GET','/')[0],200)
                code,body=request('POST','/api/report',{'date':'2026-07-04'})
                self.assertEqual(code,200);self.assertEqual(json.loads(body)['active_customers'],5)
                code,body=request('POST','/api/enqueue',{'date':'2026-07-04'});self.assertEqual(json.loads(body)['created'],2)
                code,body=request('POST','/api/enqueue',{'date':'2026-07-04'});self.assertEqual(json.loads(body)['created'],0)
                code,body=request('GET','/api/tasks');task=json.loads(body)[0]['id']
                self.assertEqual(request('POST','/api/review',{'id':task,'status':'approved','actor':'Demo reviewer'})[0],200)
                self.assertEqual(request('POST','/api/report',{'date':'bad'})[0],400)
