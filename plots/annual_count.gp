# 從專案根目錄執行：gnuplot plots/annual_count.gp
set encoding utf8
set datafile separator comma
set datafile columnheaders
set terminal pngcairo size 1000,720 enhanced font "Microsoft YaHei,25"
set output "data/processed/annual_count.png"
set title "台灣地震目錄年度紀錄數" font "Microsoft YaHei,24"
set xlabel "發震年份" font "Microsoft YaHei,32"
set ylabel "目錄紀錄數（筆）" font "Microsoft YaHei,32"
set xtics 5 font "Microsoft YaHei,25"
set ytics 1000 font "Microsoft YaHei,25"
set xrange [1989.5:2025.5]
set yrange [0:*]
set grid ytics lc rgb "#d7e3e6"
set border lc rgb "#56717d"
set tmargin 5
set bmargin 7
set lmargin 12
set rmargin 4
set key off
set style fill solid 0.78 border rgb "#145369"
set boxwidth 0.78
plot "data/processed/annual_counts.csv" using 1:2 with boxes lc rgb "#168aad"
