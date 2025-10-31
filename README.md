## 📝SevenSegmentDisplay

```
    ให้น้องเขียนฟังชันก์ SevenSegmentDisplay เพื่อแสดงค่าของ x ที่รับเข้าไปในรูปแบบของ SevenSegment โดยจะรับค่า x ที่จะเป็นจำนวนเต็มที่ไม่น้อยกว่าศูนย์ หากข้อมูลที่รับเข้าไม่ตรงตามเงื่อนไขให้ถือว่า x = 0
```
![alt text](Seven-segment-display.png)
```
    โดยที่เมื่อต้องการแสดงค่าในส่วนของ a, g, d จะแทนด้วย "__" และ b, c, e, f แทนด้วย "|" และในตำแหน่งที่ว่างหรือไม่แสดงจะให้แทนด้วย "." เช่น 8 จะอยู่ในรูปแบบดังนี้
    .__.
    |__|
    |__|
```
## 📥Input(s)
```
    int x : ต้องเป็นจำนวนเต็มที่ไม่น้อยกว่าศูนย์ ถ้าหากไม่ตรงตามเงื่อนไขถือว่าเป็น 0
```

## 📤Output(s)
```
    str 
    ข้อความที่เมื่อ print ออกมาแล้วอยู่รูปแบบของ SevenSegment
```

## ⚙️Function

The function is defined in the file `SevenSegmentDisplay.py` as the following:
>This is your default function for this Quiz

```python
def SevenSegmentDisplay(x):

    return result
```

## 💡 Example 
### 💡 Example1 
**Input**  
```python
SevenSegmentDisplay(8)
```

**Output**
```
# result = ".__.\n|__|\n|__|"
# "\n" คือการ enter ให้ขึ้ยบรรทัดใหม่
.__.
|__|
|__|
```
### 💡 Example2
**Input**  
```python
SevenSegmentDisplay(1)
```

**Output**
```
# result = "....\n...|\n...|"
# "\n" คือการ enter ให้ขึ้ยบรรทัดใหม่
....
...|
...|
```
### 💡 Example3
**Input**  
```python
SevenSegmentDisplay(99)
```

**Output**
```
# result = .__..__.\n|__||__|\n.__|.__|
# "\n" คือการ enter ให้ขึ้ยบรรทัดใหม่
.__..__.
|__||__|
.__|.__|
```
### 💡 Example4
**Input**  
```python
SevenSegmentDisplay("99")
```

**Output**
```
# result = .__.\n|..|\n.|__|
# "\n" คือการ enter ให้ขึ้ยบรรทัดใหม่
# input ไม่ตรงตามเงื่อนไขถือว่าเป็น 0
.__.
|..|
|__|
```


## 📂Material
```python
0 = ".__.\n|..|\n|__|"
.__.
|..|
|__|
1 = "....\n...|\n...|"
....
...|
...|
2 = ".__.\n __|\n|__."
.__.
 __|
|__.
3 = ".__.\n.__|\n.__|"
.__.
.__|
.__|
4 = "....\n|__|\n...|"
....
|__|
...|
5 = ".__.\n|__.\n.__|" 
.__.
|__.
.__|
6 = ".__.\n|__.\n|__|" 
.__.
|__.
|__|
7 = ".__.\n...|\n...|"
.__.
...|
...|
8 = ".__.\n|__|\n|__|"
.__.
|__|
|__|
9 = ".__.\n|__|\n.__|"
.__.
|__|
.__|
```
## ▶️ To Run a Test Case  

### 🪟 Windows 
    run a file name "run_window.ps1"
### 🍎 macOS
    run a file name "run_macos.sh"

## 🚨 Importance  

⚠️ **Always commit and push your code to origin before calling the TA to submit your quiz!**  
🚀 This ensures your latest work is saved and reviewed correctly.
