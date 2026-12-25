import benchmark as b
import os
D = [("Send me the file now.", 0), ("This is wrong. Redo it.", 0),
     ("I won't join the meeting.", 0), ("Why is my request not approved?", 0),
     ("Can you send me the file today?", 1), ("I will join the meeting ten minutes late.", 1),
     ("Please check the attached design and share comments.", 1),
     ("I have a question about the test schedule.", 1),
     ("Thank you for your help. Could you please send the file when convenient?", 2),
     ("I am sorry, but I may be ten minutes late. Thank you for understanding.", 2),
     ("When you have a moment, I would be grateful for your comments on the design.", 2),
     ("Excuse me for interrupting. May I ask about the test schedule?", 2)]
b.CASES = [(f"N{i}", "General workplace message", "Japanese Manager", t, b.LABELS[d])
           for i, (t, d) in enumerate(D)]
b.OUT = os.getenv("OUT", "benchmark_new_v2.csv")
b.main()