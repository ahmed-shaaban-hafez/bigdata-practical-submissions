# مهمة البيج داتا النهائية (PySpark)

تحليل درجات طلبة باستخدام Apache Spark (PySpark).

## الملفات

```
students.py                        الكود
Students Performance Dataset.csv   الداتاسيت
screenshots.pdf                    صور التشغيل والنتايج
high_students/                     الطلبة اللي جابوا 80 أو أكتر بعد ما اتحفظوا في CSV
README.md
```

## الداتاسيت

من Kaggle:
<https://www.kaggle.com/datasets/mahmoudelhemaly/students-grading-dataset>

5000 طالب، وفيه اسم الطالب (`First_Name`, `Last_Name`) والدرجة الكلية (`Total_Score`).

## التشغيل

```bash
pip install pyspark
python students.py
```

## الكود بيعمل إيه

1. بيعمل `SparkSession`.
2. بيقرأ ملف الـ CSV في DataFrame.
3. بيعرض كل البيانات.
4. بيطبع الـ schema.
5. بياخد الطلبة اللي درجتهم 80 أو أكتر.
6. بيطبع عدد الطلبة.
7. بيطبع متوسط الدرجات.
8. بيعرض الأسماء والدرجات بس.
9. بيحفظ الطلبة اللي جابوا 80 أو أكتر في فولدر `high_students`.

النتيجة: عدد الطلبة 5000، ومتوسط الدرجة 71.65، وعدد اللي جابوا 80 أو أكتر 654 طالب.

الصور في `screenshots.pdf`.
