set encoding utf8
set datafile separator comma
set datafile columnheaders
set terminal pngcairo size 1000,720 enhanced font "Microsoft YaHei,25"
set output "data/processed/depth_distribution.png"
set title "震源深度區間分布" font "Microsoft YaHei,24"
set xlabel "震源深度區間（km）" font "Microsoft YaHei,32"
set ylabel "目錄紀錄數（筆）" font "Microsoft YaHei,32"
set xtics rotate by -25 font "Microsoft YaHei,20"
set ytics 5000 font "Microsoft YaHei,20"
set yrange [0:*]
set grid ytics lc rgb "#d7e3e6"
set border lc rgb "#56717d"
set tmargin 4
set bmargin 7
set lmargin 12
set rmargin 4
set key off
set style fill solid 0.78 border rgb "#145369"
set boxwidth 0.72
plot "data/processed/depth_distribution.csv" using 1:5:xtic(2) with boxes lc rgb "#2a9d8f"
