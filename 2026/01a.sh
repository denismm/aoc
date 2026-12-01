sort | uniq -c | sort -n | tail -3 | awk '{print $2}' > /tmp/aoc01a.tmp; echo '* * p' >> /tmp/aoc01a.tmp; dc /tmp/aoc01a.tmp
