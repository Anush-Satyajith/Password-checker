# Password Strength Checker with Crack Time Estimation

## Run

```bash
python main.py
```

## Example Run

```text
Password Strength Checker with Crack Time Estimation
----------------------------------------------------
1) Check my password
2) Generate a strong password and check it
Choose an option (1/2): 1
Enter password: hello123

Results
----------------------------------------------------
Score: 40/100
Strength level: Medium
Estimated crack time: 60.15 days
```

## Notes

- Score is based on length and character variety.
- Crack time assumes 1,000,000,000 guesses per second.
- Suggestions are shown only when password strength is `Weak`.
