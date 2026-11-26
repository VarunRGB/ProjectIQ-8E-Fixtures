const http=require("node:http");
http.createServer((req,res)=>{res.end("PIQ Node smoke");}).listen(8765,"127.0.0.1");
