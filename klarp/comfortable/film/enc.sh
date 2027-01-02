cd /tmp/claude-0/s/608755939280/scratchpad/k5
nice ffmpeg -v error -y -framerate 30 -i full/%05d.jpg -i mix_final.wav -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart -t 626.25 klarp5_full.mp4; ls -la klarp5_full.mp4
