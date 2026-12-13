set encoding utf8
set datafile separator comma
set datafile columnheaders
set terminal pngcairo size 1000,720 enhanced font "Microsoft YaHei,25"
set output "data/processed/magnitude_depth_scatter.png"
set title "地震規模與震源深度分布" font "Microsoft YaHei,24"
set xlabel "地震規模（ML）" font "Microsoft YaHei,32"
set ylabel "震源深度（km）" font "Microsoft YaHei,32"
set xtics font "Microsoft YaHei,25"
set ytics font "Microsoft YaHei,25"
set grid lc rgb "#d7e3e6"
set border lc rgb "#56717d"
set tmargin 5
set bmargin 7
set lmargin 12
set rmargin 4
set key off
set xrange [*:*]
set yrange [*:*]
plot "data/processed/magnitude_depth_scatter.csv" using 1:2 with points pt 7 ps 0.35 lc rgb "#167d9a"
