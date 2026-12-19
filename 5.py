kitob = {
   "Malika": "933",
    "Vali": "99",
    "Sardor": "997",
    "Aziza": "99894",
     "Ali": "9989"
}

natija = sorted(kitob.items(), key=lambda p: len(p[0]))

print(natija)