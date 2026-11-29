#!/usr/bin/env bash
# Prints the total of today's sales. Run from the project root.
python3 -c "from pricing import calc_total; print('daily total:', calc_total([19.99, 5.01], 0.21))"
