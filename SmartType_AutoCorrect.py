# SmartType 100% FINAL - By Nisha - Upar wala bhi khud theek hoga
import tkinter as tk

AI_DICT = {
    "helo":"hello","hekko":"hello","heloo":"hello","hii":"hi","hy":"hi",
    "gud":"good","godd":"good","mornig":"morning","plese":"please","plz":"please","pls":"please",
    "ue":"you","u":"you","ur":"your","yr":"your",
    "pythn":"python","pyton":"python","codng":"coding","codeing":"coding",
    "lern":"learn","lerning":"learning","skool":"school","schol":"school",
    "freind":"friend","frnd":"friend","frndz":"friends",
    "becuase":"because","bcz":"because","teh":"the","thier":"their",
    "adress":"address","recieve":"receive","dont":"don't","cant":"can't","wont":"won't","im":"I'm",
    "tommorow":"tomorrow","amazng":"amazing","realy":"really",
    "studing":"studying","thnks":"thanks","thnk":"thank","welcom":"welcome","sory":"sorry",
    "hapyy":"happy","beautifull":"beautiful","lovly":"lovely",
    "wrk":"work","wrking":"working","homwork":"homework",
    "kesa":"kaisa","kesaa":"kaisa","kaisaa":"kaisa","kaisekaisa":"kaisa kaisa",
    "kia":"kya","kyu":"kyun","ku":"kyun","ap":"aap","app":"aap","tm":"tum",
    "kidr":"kidhar","kdr":"kidhar","kha":"kahan","kr":"kar","kro":"karo","krna":"karna",
    "hu":"hun","ha":"hai","hod":"ho","hoo":"ho","nhi":"nahi","nh":"nahi","ni":"nahi",
    "acah":"acha","achha":"acha","bht":"bohat","boht":"bohat","bhot":"bohat","zada":"zyada",
    "kese":"kaise","kaisy":"kaise","kb":"kab","aj":"aaj","thk":"theek","thek":"theek","thik":"theek",
    "yar":"yaar","jano":"jaanu","janu":"jaanu","btao":"batao","dkho":"dekho",
    "khna":"khana","sch":"sach","jhot":"jhoot","piyar":"pyaar","mohabat":"mohabbat","dst":"dost",
    "zindgi":"zindagi","dunia":"duniya","shukrya":"shukriya","bhen":"behan","bcha":"bacha",
    "pesa":"paisa","kam":"kaam","ghr":"ghar","skul":"school","khl":"khel","ao":"aao",
    "rha":"raha","rhi":"rahi","rhy":"rahe","kch":"kuch","sb":"sab","mtlb":"matlab",
    "khus":"khush","pgl":"pagal","suko":"sukoon","sukon":"sukoon","sakon":"sukoon",
}
VALID = {"hi","hello","kya","hal","hai","ho","what","is","your","name","kaise","kaisa","kahan","kab","kyun","kaam","kuch","aaj","kal","acha","bura","sach","dost","tum","aap","hum","main","mera","the","and","you","good","morning","please","thanks","love","school","work","home","friend","sukoon","zindagi","duniya","ghar"}

def ai_correct(w):
    low=w.lower()
    if low in VALID: return w
    if low in AI_DICT: return AI_DICT[low]
    if low.endswith("d") and low[:-1] in VALID: return low[:-1]
    return w

root = tk.Tk()
root.title("SmartType 100% FINAL - By Nisha")
root.geometry("440x720")
root.configure(bg="#0F172A")
tk.Label(root, text="✨ SmartType PRO", font=("Arial", 21, "bold"), bg="#0F172A", fg="white").pack(pady=(12,0))
tk.Label(root, text="Type + Copy-Paste + Auto Correct • By Nisha", font=("Arial", 10), bg="#0F172A", fg="#94A3B8").pack()
tk.Label(root, text="👇 Yahan Type Karo Ya PASTE Karo 👇", font=("Arial", 10, "bold"), bg="#0F172A", fg="#4ADE80").pack(pady=8)

text_box = tk.Text(root, height=6, font=("Arial", 14), bg="white", fg="#0F172A", wrap="word", padx=12, pady=10, relief="flat")
text_box.pack(fill="x", padx=15)

corr_var = tk.StringVar(value="Type karo...")
tk.Label(root, textvariable=corr_var, font=("Arial", 12, "bold"), bg="#DCFCE7", fg="#166534", wraplength=380, padx=12, pady=10).pack(fill="x", padx=15, pady=10)
status_var = tk.StringVar(value="🟢 AI Active - Upar wala bhi khud theek hoga")
tk.Label(root, textvariable=status_var, font=("Arial", 10, "bold"), bg="#0F172A", fg="#4ADE80").pack()

is_fixing = False
def live_fix(event=None):
    global is_fixing
    if is_fixing: return
    # Sirf jab SPACE ya ENTER ya last letter likha ho
    txt = text_box.get("1.0", "end-1c")
    if not txt.strip(): return
    words = txt.split()
    if not words: return
    if len(words) < 2: return
    last = words[-2]
    corrected = ai_correct(last)
    if corrected != last:
        is_fixing = True
        # Upar wala box khud badlo
        cursor = text_box.index("insert")
        # Aakhri word delete karke sahi wala likho
        text_box.delete("insert-{}c".format(len(last)), "insert")
        text_box.insert("insert", corrected)
        corr_var.set(f"✅ Auto-Corrected: {corrected}")
        status_var.set(f"✨ Upar bhi fix ho gaya: {last} -> {corrected}")
        is_fixing = False
    else:
        corr_var.set("✅ Perfect! Sab sahi hai!")
    # Neeche suggestion update
    s = ["\""+last+"\"", corrected, "kaise"]
    b1.config(text=s[0]); b2.config(text=s[1]); b3.config(text=s[2])

def fix_all():
    txt = text_box.get("1.0", "end-1c")
    corrected = " ".join([ai_correct(w) for w in txt.split()])
    text_box.delete("1.0","end")
    text_box.insert("1.0", corrected)
    corr_var.set(f"✅ Auto-Corrected: {corrected}")
    status_var.set("✨ Fix All - Upar wala bhi theek!")

def on_paste(event=None):
    root.after(100, fix_all)
    return None

#text_box.bind("<KeyRelease>", live_fix)
text_box.bind("<space>", lambda e: root.after(50, live_fix))
text_box.bind("<<Paste>>", on_paste)
text_box.bind("<Control-v>", on_paste)
text_box.bind("<Control-V>", on_paste)

btn_row = tk.Frame(root, bg="#0F172A")
btn_row.pack(fill="x", padx=15, pady=8)
tk.Button(btn_row, text="🗑️ Clear", font=("Arial", 10, "bold"), bg="#EF4444", fg="white", relief="flat", padx=12, pady=6, command=lambda: [text_box.delete("1.0","end"), corr_var.set("")]).pack(side="left")
tk.Button(btn_row, text="✨ Fix All", font=("Arial", 10, "bold"), bg="#F59E0B", fg="white", relief="flat", padx=12, pady=6, command=fix_all).pack(side="left", padx=8)
tk.Button(btn_row, text="📋 Copy", font=("Arial", 10, "bold"), bg="#2563EB", fg="white", relief="flat", padx=12, pady=6, command=lambda: root.clipboard_append(text_box.get("1.0","end-1c"))).pack(side="right")

sug = tk.Frame(root, bg="#E2E8F0")
sug.pack(fill="x", side="bottom")
def pick_sug(txt):
    t = text_box.get("1.0","end-1c").strip().split()
    if t:
        t[-1]=txt.replace('"','')
        text_box.delete("1.0","end"); text_box.insert("1.0"," ".join(t)+" ")
        live_fix()
b1 = tk.Button(sug, text='"helo"', font=("Arial", 12), bg="#E2E8F0", fg="#334155", relief="flat", command=lambda: pick_sug(b1.cget("text")))
b1.pack(side="left", expand=True, fill="x", ipady=10)
b2 = tk.Button(sug, text="hello", font=("Arial", 12, "bold"), bg="white", fg="#2563EB", relief="flat", command=lambda: pick_sug(b2.cget("text")))
b2.pack(side="left", expand=True, fill="x", ipady=10)
b3 = tk.Button(sug, text="kaise", font=("Arial", 12), bg="#E2E8F0", fg="#334155", relief="flat", command=lambda: pick_sug(b3.cget("text")))
b3.pack(side="left", expand=True, fill="x", ipady=10)

kb = tk.Frame(root, bg="#1E293B")
kb.pack(fill="x", side="bottom", padx=8, pady=8)
def type_key(k):
    text_box.insert("insert", k)
    live_fix()
for r, letters in enumerate(["qwertyuiop","asdfghjkl","zxcvbnm"]):
    f = tk.Frame(kb, bg="#1E293B"); f.pack(pady=2)
    if r==2:
        tk.Button(f, text="⌫", font=("Arial", 12, "bold"), bg="#475569", fg="white", width=4, relief="flat", command=lambda: text_box.delete("insert-1c")).pack(side="left", padx=2)
    for ch in letters:
        tk.Button(f, text=ch, font=("Arial", 12, "bold"), bg="white", fg="#0F172A", width=3, relief="flat", command=lambda c=ch: type_key(c)).pack(side="left", padx=2)
sf = tk.Frame(kb, bg="#1E293B"); sf.pack(pady=2)
tk.Button(sf, text="SPACE  •  Auto-Correct", font=("Arial", 11, "bold"), bg="#2563EB", fg="white", width=28, relief="flat", command=lambda: type_key(" ")).pack()
root.mainloop()