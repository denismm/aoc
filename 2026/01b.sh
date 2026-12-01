sort | uniq -c | sort -n | head -3 | awk '{print $2}' > /tmp/aoc01b.tmp; echo '* * p' >> /tmp/aoc01b.tmp; dc /tmp/aoc01b.tmp
