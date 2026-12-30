cd /tmp/claude-0/s/608755939280/scratchpad/klarp2
ffmpeg -v error -y -framerate 30 -i full/%05d.jpg -i mix_final.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart -t 540.3 klarp2_full.mp4; ls -la klarp2_full.mp4
