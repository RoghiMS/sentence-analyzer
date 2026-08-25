user_name = input("Please Enter your sentence: " )
user_name = user_name.strip()   #اینجا فاصله های اضافی رو از چپ و راست حذف می کند تا جمله اصلی مشخص شود


#اگر کاربر جمله ننوشته باشد هشدار نوشتن یک جمله صحیح می دهد در غیر اینصورت موارد خواسته شده را محاسبه میکند
if   not " " in user_name:
    print("Warning!!!!!!! your sentence is not correct. you write just one word or if you write a sentence please use space between your word")
else:
    print(f"Number of characters: {len(user_name)}")

number_of_words = user_name.split()
print(f"Number of words: {len(number_of_words)}")

print(f"Uppercase: {user_name.upper()}")
print(f"lowercase: {user_name.lower()}")

#بررسی میکند ایا پایتون در جمله وجود دارد یا نه
if "python" in number_of_words:
    print(f"Python exists in sentence: {True}")  
else:
    print(f"Python exists in sentence: {False}")