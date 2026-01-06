# DJI Hof RTMP Client
Application: software for connection video streamed by DJI Mavic to internal ML solution
## How to test with DJI Mavic
1. Install `nginx`. Use `nginx.conf` as running configuration. 
2. Run `nginx -t` to test configuration. Should respond:

``nginx: the configuration file /usr/local/etc/nginx/nginx.conf syntax is ok``

``nginx: configuration file /usr/local/etc/nginx/nginx.conf test is successful``

3. Run `nginx` to start the server. Verify `nginx` is running on port `1935`.
4. On DJI Mavic configure RTMP server `rtmp://[ip-address]/live`
5. Run `rtmp_client.py`. Make sure `PyAV` connects to the correct server URL

**Note:**
The IP Address of the server should be either avaliable from the external internet (public IP not covered by NAT), or in the same network as smartphone, which is used as a DJI remote control.

## How to test on local machine
1. Go through steps 1-3 from **"How to test with DJI Mavic"**.
2. Install `ffmpeg` library.
3. Run `ffmpeg -re -i [input-file-name].mp4 -c copy -f flv rtmp://[ip-address]/live`. This will start streaming of mp4 file to our `nginx` server.

You should observe something like:

``
frame=   32 fps=0.0 q=-1.0 size=     102KiB time=00:00:00.50 bitrate=1674.5kbits/s speed=0.994x elapseframe=   64 fps= 64 q=-1.0 size=     106KiB time=00:00:01.03 bitrate= 843.5kbits/s speed=1.03x elapsedframe=   95 fps= 63 q=-1.0 size=     108KiB time=00:00:01.56 bitrate= 563.0kbits/s speed=1.04x elapsedframe=  127 fps= 63 q=-1.0 size=     111KiB time=00:00:02.08 bitrate= 435.1kbits/s speed=1.03x elapsedframe=  159 fps= 63 q=-1.0 size=     115KiB time=00:00:02.61 bitrate= 360.4kbits/s speed=1.04x elapsedframe=  190 fps= 63 q=-1.0 size=     219KiB time=00:00:03.13 bitrate= 572.1kbits/s speed=1.04x elapsedframe=  222 fps= 63 q=-1.0 size=     243KiB time=00:00:03.66 bitrate= 542.4kbits/s speed=1.04x elapsedframe=  254 fps= 63 q=-1.0 size=     373KiB time=00:00:04.20 bitrate= 727.0kbits/s speed=1.04x elapsedframe=  286 fps= 63 q=-1.0 size=     378KiB time=00:00:04.73 bitrate= 654.8kbits/s speed=1.04x elapsedframe=  317 fps= 63 q=-1.0 size=  ``

4. Run `rtmp_client.py`. Make sure `PyAV` connects to the correct server URL
