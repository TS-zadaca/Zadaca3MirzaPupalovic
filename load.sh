set -e
mkdir -p ponavljanje
python -m http.server 8791 --bind 127.0.0.1 --directory lokalno >/dev/null 2>&1 &
server=$!
trap 'kill "$server"' EXIT
for n in 1 5 10; do
 python -m locust --headless -u "$n" -r 2 -t 20s --csv "ponavljanje/n$n" --only-summary
done
