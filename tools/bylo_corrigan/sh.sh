python3 sheet.py $1 $(python3 -c "import sys;print(*[float(x)/1.12+.4 for x in sys.argv[1:]])" ${@:2})
