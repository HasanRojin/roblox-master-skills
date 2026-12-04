# ফেরিওয়ালা NPC: কী করা হয়েছে (মাস্টার স্কিল রেফারেন্স)

এই ফাইলটা পরের কাজে দেখার জন্য। পুরো বিবরণ আর লেখা বদলানোর গাইড আছে `F:\all scat\npc-shop\BUILD-LOG.md` ও `MESSAGES-GUIDE.md`-তে।

## কাজের ধরন

- Place: Bangla Tower। NPC: ফেরিওয়ালা।
- মুদ্রা: গেমের আগের Taka (`ATMSystem.MoneyService`)। নতুন মুদ্রা বানানো হয়নি।
- দোকান: গেমের `ShopDataModule` + `ShopServer Cloud`। নতুন দোকান বানানো হয়নি।
- মেনু: `BoxingSystem`-এর `DialogModule` (Gloves Vendor-এর মতো)।

## নিয়ম (পরের কাজের জন্য)

1. **আগে আলোচনা শেষ, তারপর কাজ।** ব্যবহারকারী "শুরু করো" না বলা পর্যন্ত Studio-তে কিছু বদলানো যাবে না।
2. **পুরোনো স্ক্রিপ্ট বদলাবেন না।** `ShopDataModule`, `ShopServer Cloud`, `MoneyService`, `DialogModule`, Gloves Vendor-এর স্ক্রিপ্ট: শুধু পড়া যাবে।
3. **নতুন জিনিস আলাদা নামে বানান।** যেমন `FeriwalaServer`, `FeriwalaClient`, `FeriwalaConfig`।
4. **Studio-র আইডি বদলায়।** নতুন সেশনে `list_roblox_studios` দিয়ে আইডি নিন।
5. **Source বসানোর পর Play করে দেখুন।** শুধু কোড লিখে "ঠিক আছে" বলবেন না।
6. **Server-এ LocalScript চলে না।** সার্ভারের NPC-র অ্যানিমেশন সার্ভার থেকেই চালাতে হয়।
7. **কেনাকাটা সার্ভারে যাচাই।** ক্লায়েন্ট শুধু আইটেম ID পাঠাবে।
8. **অ্যাডমিন কমান্ড সার্ভারে যাচাই।** UserId-র তালিকা সার্ভারের স্ক্রিপ্টে থাকবে।

## কোথায় কী আছে

- লেখা বদলানো: `ReplicatedStorage.FeriwalaConfig`
- হাঁটা ও অ্যাডমিন কমান্ড: `ServerScriptService.FeriwalaServer`
- মেনু, বাবল, দোকান: `StarterPlayer.StarterPlayerScripts.FeriwalaClient`
- আসল মডেলের কপি: `ServerStorage.FeriwalaTemplate`
- স্পন এলাকা: `Workspace.FeriwalaSpawn`

## যা এখনো বাকি

- চোখে দেখে হাঁটার অ্যানিমেশন যাচাই।
- অ্যাডমিন না এমন অ্যাকাউন্টে কমান্ড আটকায় কি না।
- ৩০ সেকেন্ড পর পর মেসেজ।
- পুরোনো বাবল মেনুর লেখা ঢাকে কি না।
- পুরোনো আসল মডেল `Workspace.feriwala` (ছোট f) সরানো হয়নি।
