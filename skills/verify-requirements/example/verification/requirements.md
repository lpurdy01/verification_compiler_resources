# Requirements: bill splitter

Test command: `python3 -m unittest -q`

## REQ-001: The shares add up
For every total of 0 cents or more and every group of 1 or more people, the shares add up to exactly the total.

- code: split_bill.py#split_bill
- test: test_split_bill.py#SplitBill.test_shares_add_up

## REQ-002: The split is fair
There is one share per person. No two shares differ by more than 1 cent, and the larger shares come first.

- code: split_bill.py#split_bill
- test: test_split_bill.py#SplitBill.test_shares_are_fair

## REQ-003: Bad input is refused
A group of fewer than 1 person raises ValueError. A total below 0 raises ValueError.

- code: split_bill.py#split_bill
- test: test_split_bill.py#SplitBill.test_bad_input_is_refused
