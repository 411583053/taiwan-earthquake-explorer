set encoding utf8
set datafile separator comma
set datafile columnheaders
set terminal pngcairo size 1000,720 enhanced font "Microsoft YaHei,25"
set output "data/processed/magnitude_distribution.png"
set title "地震規模區間分布" font "Microsoft YaHei,24"
set xlabel "地震規模（ML）" font "Microsoft YaHei,32"
set ylabel "目錄紀錄數（筆）" font "Microsoft YaHei,32"
set xtics rotate by -35 font "Microsoft YaHei,18"
set ytics 10000 font "Microsoft YaHei,20"
set yrange [0:*]
set grid ytics lc rgb "#d7e3e6"
set border lc rgb "#56717d"
set tmargin 4
set bmargin 9
set lmargin 12
set rmargin 4
set key off
set style fill solid 0.78 border rgb "#145369"
set boxwidth 0.72
plot "data/processed/magnitude_distribution.csv" using 1:5:xtic(2) with boxes lc rgb "#168aad"
