# ইনস্টল করা Roblox Panjabi প্লাগইনের ব্যবহার

স্কিলের নাম **roblox-panjabi**। প্লাগইন enabled থাকলে সমর্থিত নতুন চ্যাটে স্কিলটি নির্বাচন করে reference ছবি দাও। ডেস্কটপে `/` লিখে স্কিলের নাম খুঁজে বেছে নেওয়া যায়; `$roblox-panjabi` দিয়েও explicit invocation করা যায়। বিভিন্ন client ও workspace-এ availability আলাদা হতে পারে।

উদাহরণ: **পাঞ্জাবি স্কিল ব্যবহার করে এই ছবির রং, গলা ও হাতার নকশা নিয়ে একটি Roblox পাঞ্জাবি বানাও।**

নিজে original design চাইলে ছবি ছাড়াও কয়টি ও কী ধরনের পাঞ্জাবি চাই লিখবে। প্রতি ডিজাইনে folds-সহ একটি585x559RGBA PNG; প্রয়োজনীয় preview ও ZIP থাকবে। পায়জামা হলে feet/sole ঢাকা থাকবে। সম্পূর্ণ sari-style outfit হলে Classic Shirt+Classic Pants জোড়া লাগতে পারে।

প্যাকের SKILL.md, references/, assets/ ও scripts/ একসঙ্গে ব্যবহার করতে হবে। প্লাগইন নিজে নতুন image model যোগ করে না; কাজের চ্যাটে image generation এবং PNG/alpha editing-এর সুবিধা থাকা প্রয়োজন।
