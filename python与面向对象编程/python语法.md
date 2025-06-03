## 基础语法

### 输入和输出
`input`函数从键盘获取输入数据，输入的任何数据都以字符串形式存到程序中
`print`函数输出文本和变量。格式`print(val, sep=" ",end="\n")`

### 函数定义与调用
函数通常由以下几部分组成：
1. 函数名：函数名用于标识函数，以便在代码中调用它时使用。
2. 参数：参数是函数在执行时所需的数据。
3. 函数体：函数体是函数的实际代码逻辑，由若干语句组成。
4. 返回值：返回值是函数体代码执行过后的运行结果。
自定义函数语法格式：
```python
def function_name([parameter_list]): 
    ['''注释信息'''] 
    [function_body]
    return [result]
```
- `def`: 自定义函数的关键字。
- `function_name`： 函数名称，在调用函数时使用，命名需要符合标识符命名规则。
- `()` : 函数的特征，用来书写参数列表。
- `parameter_list`： 用来接收函数运行时所需的外部数据（此章节不讲解）。
- `:`：Python 固定语法。
- `注释信息`：非必须部分，函数的注释内容，通常是说明该函数的功能、要传递的参数的作用等。
- `function_body`：函数体，用来实现函数功能的逻辑代码。
- `return [result]`: 用来结束函数或将函数运行结果返回
调用函数就是执行函数，一般的格式为`function_name([paras_val])`
函数返回值指函数调用后，得到的处理结果。
函数参数值函数执行时，执行过程中需要的数据，根据场景不同分为`实际参数`和`形式参数`。
- `实际参数`: 也称为实参，是在函数调用时需要被传递的数据，可以是任意形式能得到一个具体值的表达式。
- `形式参数`: 也称为形参，是函数在定义在函数参数列表中的变量，用来接收数据，并在函数执行时通过形参使用接收的数据，所以形参只能是变量。

### 数据类型
数字型（**整型int**、**浮点型float**、**布尔型bool**、复数型）
非数值型（**字符串型str**、列表list、元组tuple、字典dict）
按数据特性可分为：
- 不可变数据类型：Number（数字）、bool（布尔类型）、String（字符串）、Tuple（元组）。
- 可变数据类型：List（列表）、Dictionary（字典）、Set（集合）。
类型转换
变量 = 要转换为的类型（元数据），不会改变源数据
int()可以将float/整数类型的字符串转成整型
float()可以将int/数字类型的字符串（整数和小数）转为浮点型
str()可以其他类型的数据转为字符串类型

### 运算符
- 算术运算符
![[Pasted image 20250602104240.png]]
- 比较（关系）运算符
![[Pasted image 20250602104306.png]]
- 赋值运算符
![[Pasted image 20250602104317.png]]
- 逻辑运算符
![[Pasted image 20250602104327.png]]
- 成员运算符
![[Pasted image 20250602104338.png]]
- 身份运算符
![[Pasted image 20250602104349.png]]
- 运算符优先级
![[Pasted image 20250602104408.png]]
- 三目运算符
Python 中也提供三目运算符，但语法上与传统的三目运算符并不相同。可以将 Python 中的三目运算符理解成是 `if-else` 分支语句的简化单行模式。
语法格式： `[on_true] if [expression] else [on_false]`
- `on_true`: 条件为真时的结果
- `on_false`: 条件为假时的结果
- `expression`: 判断条件
Python 会先判断 `expression` 条件表达式的结果：
- 如果条件为真，则结果为 `[on_true]` 的值
- 如果条件为假，则结果为 `[on_false]` 的值
### 数据结构
- 字符串操作
	- `len()` 用来获取参数字符串的字符个数，该函数并不是字符串类型特有的，而是一个通用函数
	- `count()` 返回 `str` 在 `string` 里面出现的次数，如果 `start` 或者 `end` 指定则返回指定范围内 `str` 出现的次数`count(str, start, end)`
	- `index()` 检测 `sub` 是否包含在 `string` 中，如果 `start` 和 `end` 指定范围，则检查是否包含在指定范围内，如果是返回开始的索引值，否则抛出一个异常 `index(sub, start, end)`
	- `rindex()` 作用同 `index()`,查找子串时从右侧查找，若找不到会抛出一个异常 `rindex(sub, start, end)`
	- `find()` 检测 `sub` 是否包含在 `string` 中，如果 `start` 和 `end` 指定范围，则检查是否包含在指定范围内，如果是返回开始的索引值，否则返回 `-1` `find(sub, start, end)`
	- `rfind()` 作用同 `find()`,查找子串时从右侧查找，若找不到返回 `-1` `rfind(sub, start, end)`
	- `replace()` 把 `string` 中的 `old` 替换成 `new`,如果 `max` 指定，则替换不超过 `max` 次.`replace(old, new, max)`
	- `startswith()` 检查字符串是否是以 `prefix` 开头，是则返回 `True`，否则返回 `False`。如果 `start` 和 `end` 指定值，则在指定范围内检查. `startswith(prefix, start, end)`
	- `endswith()` 检查字符串是否是以 `suffix` 结束，是则返回 `True`，否则返回 `False`。如果 `start` 和 `end` 指定值，则在指定范围内检查. `endswith(suffix, start, end)`
	- `isalpha()` 如果 `string` 至少有一个字符并且所有字符都是字母则返回 `True`, 否则返回 `False`
	- `isdigit()` 如果 `string` 只包含数字则返回 `True` 否则返回 `False`
	- `isalnum()` 如果 `string` 至少有一个字符并且所有字符都是字母或数字则返回 `True` ,否则返回 `False`
	- `isspace()` 如果 `string` 中只包含空格，则返回 `True`，否则返回 `False`
	- `isupper()` 如果 `string` 中包含至少一个区分大小写的字符，并且所有这些(区分大小写的)字符都是大写，则返回 `True`，否则返回 `False`
	- `islower()` 如果 `string` 中包含至少一个区分大小写的字符，并且所有这些(区分大小写的)字符都是小写，则返回 `True`，否则返回 `False`
	- `istitle()` 如果 `string` 是标题化的（所有单词首字符是大写）则返回 `True`，否则返回 `False`
	- `capitalize()` 把字符串的第一个字符大写
	- `title()` 返回**标题化**的 `string`，就是说所有单词都是以大写开始，其余字母均为小写
	- `upper()` 转换 `string` 中的小写字母为大写
	- `lower()` 转换 `string` 中的小写字母为小写
	- `center()` 返回一个原字符串居中,并使用空格填充至长度 `width` 的新字符串，如果指定 `fillchar` 参数，则使用指定字符填充，`fillchar` 参数长度只能为 `1`,`center(width, fillchar)`
	- `ljust()` 返回一个原字符串左对齐,并使用空格填充至长度 `width` 的新字符串，如果指定 `fillchar` 参数，则使用指定字符填充，`fillchar` 参数长度只能为 `1`, `ljust(width, fillchar)`
	- `rjust()` 返回一个原字符串右对齐,并使用空格填充至长度 `width` 的新字符串，如果指定 `fillchar` 参数，则使用指定字符填充，`fillchar` 参数长度只能为 `1`,`rjust(width, fillchar)`
	- `strip()` 删除 `string` 左右两侧的空白字符, 如果指定 `chars` 参数，则删除左右两侧指定的字符,`strip(chars)`
	- `lstrip()/rstrip()` 删除 `string` 左/右边的空白字符, 如果指定 `chars` 参数，则删除左/右侧指定的字符, `lstrip(chars)`
	- `split()` 以 `sep` 为分隔符分割 `string` ，如果指定 `maxsplit` 参数，则仅分割 `maxsplit` 次， `split(sep, maxsplit)`
	- `splitlines()` 使用换行符`\n`分割 string，如果指定 `keepends` 参数，则结果中会保留`\n`符号, `splitlines(keepends)`
	- `partition()` 从 `sep` 出现的第一个位置起,把 `string` 分成一个 `3` 元素的元组 `(string_pre_sep,sep,string_post_sep)`， 如果 `string` 中不包含 `sep` 则 `string_pre_str == string`，其余元素为空字符串, `partition(sep)`
	- `+号` 将两个字符串连接生成一个新字符串, `+` 号两侧必须都是字符串
	- `*号` 将字符串重复 `N` 次后生成一个新字符串, `str * n`
	- `join()` 使用 `string` 连接可迭代对象中的所有元素，可迭代对象参数中的所有元素必须是字符串, `join(iterable)`
	- `encode()` 使用 `encoding` 指定的字符集，对 `string` 进行编码，转换成二进制字符串, `encode(encoding)` 
	- `decode()` 使用 `encoding` 指定的字符集，对 `string` 进行解码，转换成字符串对象， `string` 必须是二进制字符串， `decode(encoding)`
	- 切片操作，对字符串按指定的范围进行截取，得到一个子字符串，指定范围时，起始下标必须小于结束下标，且子字符串不包含结束下标，`str[start: end: step]`
- 字符串格式化
	-  使用`format()` 方法和 `f-string`（格式化字符串字面值）来进行字符串格式化。
	- `format()` 方法是一种传统的字符串格式化方法。它使用占位符 `{}` 来表示要插入的变量或值，并通过传递参数来替换这些占位符。
	- `f-string` 是 Python 3.6 及更高版本引入的一种简洁且直观的字符串格式化方法。它使用前缀 `f` 定义字符串，并使用花括号 `{}` 来插入变量或值。
	- - 详细的格式化选项可以参考[Python官方文档](https://docs.python.org/zh-cn/3.10/library/string.html#)
- 元组
	元组可以容纳多个值，按顺序存储，可通过索引访问引用，可以包含不同类型的数据，但是定义之后就不可改变，不能进行添加、修改等操作。
	定义：使用`()`小括号，用逗号`,`分隔，即使只有一个元素也必有逗号用于区分它是元组。
	元组的应用场景
	- 存储一组不可变的数据：由于元组的不可变性，它们非常适合存储一组不会发生变化的数据，如常量、配置信息等。您可以使用元组来存储相关的值，以确保数据的完整性和不变性。
	- 作为字典的键值对：元组可以作为字典的键值对使用，因为元组是不可变的，可以保证字典中的键的稳定性。相比列表，元组更适合作为字典的键，因为字典的键必须是不可变的。
	- 函数返回多个值：函数可以使用元组作为返回值，以便一次性返回多个相关的值。通过返回元组，函数可以将多个数据打包在一起，并且调用函数时可以方便地解包元组，获取其中的各个值。
	- `len()` 获取元组元素个数
	- `count()` 统计元组中参数 `value` 指定值的个数。
	- `index()` 在元组中查找 `value` 第一次出现的下标。如果指定了范围，则仅在指定范围内查找，如果查找的数据在元组中不存在，会抛出一个错误。`index(value, start,stop)`
- 列表
	一种有序、可变、异构的数据集合，存储不同类型的元素。使用`[]`定义
	列表用途：
	- 存储一组相关的数据： 列表是一种有序的数据结构，可以用于存储一组相关的数据，如学生的成绩、员工的信息、商品的价格等。通过将相关的数据放入列表中，可以方便地进行统一的管理和处理。
	- 数据的容器： 列表提供了便捷的操作方法，可以进行遍历、搜索、插入和删除等操作。通过索引，可以访问列表中的特定元素；通过遍历，可以逐个处理列表中的元素；通过方法，可以在列表中插入新元素、删除指定元素等。
	- 算法和数据结构中的应用： 列表是一种重要的数据结构，广泛应用于算法和数据结构的实现中。例如，列表可以用于实现栈（Stack）、队列（Queue）、链表（LinkedList）等数据结构，还可以用于排序算法、搜索算法等的实现。
	- `len(l)` 获取列表中元素的个数
	- `count(value)` 在列表中统计参数 `value` 出现的次数
	- `index(value, start, stop)` 在列表中查找参数 `value` 第一次出现的下标位置，如果给定范围则只在范围内查找，如果查找目标不存在则抛出错误。
	- `append(value)` 向列表最后追加元素
	- `extend(iterable)` 将一个可迭代对象的元素依次添加到列表最后
	- `insert(index, value)` 向列表指定下标位置插入一个元素，原有元素依次后移，如果指定下标超过元素个数，则插入到列表最后。
	- `del` 可以使用 `del` 关键字结合索引来删除指定位置的元素。如果指定的下标不存在则抛出一个错误。
	- `remove(value)` 在列表中删除第一个指定的数据，如果删除的数据不存在则抛出错误
	- `pop(index)` 从列表中取出并删除指定下标位置的元素，默认取出并删除最后一个元素，如果指定下标不存在，则会抛出一个错误。
	- `clear()` 清空列表
	- `sort(key, reverse)` 对列表进行排序
		- `sort` 方法默认对基本数据类型进行升序排序
		- `reverse` 参数将列表元素排序后将列表逆序，实现降序排序
		- `key` 参数用来指定排序规则
- 元组与列表的区别
	-  相同点
		- 元组和列表在 Python 中，都是有序的，可迭代的数据结构。
		- 元组和列表都是异构的，都可以存放不同数据类型的元素。
	- 不同点
		- 元组是不可变的，不可以进行增删改操作，一旦定义，无法修改
		- 列表是可变的，可以对列表中的元素进行增删改操作，空列表有实际意义
		![[Pasted image 20250602134048.png]]
- 字典
	一种容器数据类型，存储键值对的数据集合，字典无序、可变，且能存储任意类型数据。使用`{}`定义，键值对之间使用逗号分隔，使用`字典对象[key]`对数据进行访问。
	- `keys()` 用来获取字典中所有的 `key`, 保存到一个列表中，并以 `dict_keys`类型返回
	- `values()` 用来获取字典中所有的 `value` ，保存到一个列表中，并以 `dict_values` 类型返回
	- `items()` 用来获取字典中所有的键值对，每一个元素键值对都以一个元组保存，将所有元素元组保存到一个列表中，并以 `dict_items` 类型返回
	- `get(key, default)` 用来获取 `key` 对应的值，如果指定的 `key` 不存在，则返回默认值。
	- `popitem()` 用来获取并删除字典中的最后一个键值对，返回一个元组，如果字典为空时，则抛出一个错误
	- `pop(key)` 用于获取并删除字典中指定 `key` 对应的键值对。如果指定的 `key` 不存在，则抛出错误
	- `clear()` 清空字典中所有的键值对元素
- 集合
	存储多个元素，且能保证元素唯一性，相同元素只出现一次，无序所以不可通过索引或切片访问，通过`{}`或`set()`函数定义和创建集合。
	- `add(ele)` 向集合中添加一个元素,如果元素存在则不产生任何影响
	- `update(others)` 更新集合，添加来自 `others` 中的所有元素， `others` 是一个可迭代对象，如果数据在集合中存在则不更新。
	- `pop()` 从集合中移除并返回任意一个元素，如果集合为空，则抛出错误
	- `remove(elem)` 从集合中移除元素 `elem`。 如果 `elem` 不存在于集合中则抛出错误。
	- `discard(elem)` 如果元素 `elem` 存在于集合中则将其移除，如果 `elem` 不存在，则什么也不做
	- `clear()` 清空集合
	- `isdisjoint(other)` 如果集合中没有与 `other` 共有的元素则返回 `True`。 当且仅当两个集合的交集为空集合时，两者为不相交集合。
	- `issubset(other)` 检测是否集合中的每个元素都在 `other` 之中。
	- `issuperset(other)` 检测是否 `other` 中的每个元素都在集合之中。
	- `union(*other)` 返回一个新集合，其中包含来自原集合以及 `others` 指定的所有集合中的元素，`other` 可以指定多个集合。
	- `intersection(*others)` 返回一个新集合，其中包含原集合以及 `others` 指定的所有集合中共有的元素。
	- `difference(*others)` 返回一个新集合，包含原集合中在 `others` 指定的其他集合中不存在的元素。
	- `symmetric_difference(other)` 返回一个新集合，其中的元素或属于原集合或属于 `other` 指定的其他集合，但不能同时属于两者。
- 深拷贝与浅拷贝
	- 拷贝是指使用一个已存在一个对象，生成一个新的对象，两个对象在内存中具有独立的存储空间。
	- 浅拷贝是指是创建一个新的对象时，只拷贝内容是原始对象的引用，而不是创建原始对象的副本数据。
	- 深拷贝是指创建一个新的对象，并递归地复制原始对象及其所有嵌套对象的内容，而不仅仅是复制它们的引用。
	- 浅拷贝不具有数据独立性，对象的 `copy()` 方法，`copy` 模块的 `copy()` 方法，工厂方法，切片等方式得到的都是浅拷贝对象。
	- 深拷贝具有数据独立性，使用 `copy` 模块中的 `deepcopy()` 方法实现深拷贝。
	- 程序的大部分场景都使用浅拷贝。
	- 浅拷贝，深拷贝特指容器类型保存的复杂结构，对于基本类型的数据，都是引用指向（不在缓存池中的字符串对象除外）。
	- 类似公共排序方法 `sorted()` 实现就可以使用深拷贝，因为该方法返回一个排序后的新列表，该列表可能在程序其它位置被修改，避免影响原列表，深拷贝更适合。
### 流程控制
- 分支语句`if`
```python
if 表达式: 
    语句块

if 表达式: 
    语句块1
else:
    语句块2

if 表达式: 
    语句块1
elif 表达式: 
    语句块2 
...
else:
    语句块n
不同类型的表达式都支持嵌套书写
```
- 匹配语句`match`
```python
match value:
    case pattern1:
        # 处理 pattern1 匹配成功的情况
    case pattern2:
        # 处理 pattern2 匹配成功的情况
    ...
    case patternN:
        # 处理 patternN 匹配成功的情况
    case _:
        # 处理所有其他情况的匹配（相当于默认情况）
- `match` 表示匹配模式的开始
- `value` 表示需要进行匹配的目标值
- `case` 表示提供一个匹配模式
- `pattern` 表示被匹配的值，该值一般为一个字面量值。
- `-` 表示当所有模式都未匹配成功，则执行该模式下的代码块，本质上`-`是一个变量，用来匹配任意值。
- `|` 组合多个匹配值
```
- 循环语句`while` -条件循环
```python
while 条件表达式: 
    循环体
```
- 循环语句`for in`-计次循环
```python
for 迭代变量 in 对象:
    循环体
```
- 数据序列
	- `range(start,stop,step)`函数，一个用于生成整数序列的内置函数，通过指定`起始值`、`停止值`和`步长`，它能够生成一个按照指定规则递增或递减的整数序列。`range()`通常用于配合 `for-in` 循环结构中控制迭代次数或遍历特定范围的情况使用。
		- `start` : 可选参数，表示起始值，默认为 `0`。
		- `stop` : 表示结束值，不包含在范围内。
		- `step` : 可选参数， 表示步长，默认为 `1`。
	- `randint(start, stop)`
		- `start` 为随机数获取初始范围
		- `stop` 为随机数获取结束范围，包含该值。
		
- 循环嵌套
	- 循环嵌套不局限于某种循环形式，可任意相互嵌套
	- 外层循环循环一次，内层循环循环一轮
- 循环跳转
	- `break` ： 结束当前循环
	- `continue` ： 结束本次循环
- 推导式
	- 元组推导式可以利用 `range` 函数、元组、列表、字典和集合等数据类型，快速生成一个满足指定需求的元组。一般格式：`(out_exp_res for item in Sequence )`或`(out_exp_res for item in Sequence if conditional )`
		- `out_exp_res`：生成元素表达式，可以是有返回值的函数。
		- `for out_exp in Sequence`：迭代 `Sequence` 将 `out_exp` 传入到 `out_exp_res` 表达式中。
		- `if condition`：条件语句，可以过滤 `Sequenc`e 中不符合条件的值。
	- 列表推导式对比元组推导式的区别则是将圆括号改为中括号，一般格式为`[out_exp_res for item in Sequence ]`或`[out_exp_res for item in Sequence if conditional ]`
		-  `out_exp_res`：生成元素表达式，可以是有返回值的函数。
		- `for out_exp in Sequence`：迭代 `Sequence` 将 `out_exp` 传入到 `out_exp_res` 表达式中。
		- `if condition`：条件语句，可以过滤 `Sequence` 中不符合条件的值。
	- 字典推导式与前两者的区别在括号使用花括号，结果表达式需要使用键值对形式，一般格式为`{ key_expr: value_expr for value in collection }`或`{ key_expr: value_expr for value in collection if condition }`
	- 集合推导式和字典推导式的区别在结果表达是单一结果，不是键值对形式，一般格式为`{ expression for item in Sequence }`或`{ expression for item in Sequence if conditional }`
```python
# 简单的元组推导式
t1 = (x for x in range(1,10))
# 生成128位ASCII码元组
t2 = (chr(x) for x in range(128))
# 生成100以内能被7整除所有数字的元组
t3 = (x for x in range(100) if x%7==0)
# 生成99乘法表结果元组
t4 = (x*y for x in range(1,10) for y in range(1, x+1))
words = ["apple", "banana", "cherry"]
upper_words = (word.upper() for word in words)

# 简单的元组推导式
l1 = [x for x in range(1,10)]
# 生成128位ASCII码元组
l2 = [chr(x) for x in range(128)]
# 生成100以内能被7整除所有数字的元组
l3 = [x for x in range(100) if x%7==0]
# 生成99乘法表结果元组
l4 = [x*y for x in range(1,10) for y in range(1, x+1)]
# 将列表中的字符串转换为大写
words = ["apple", "banana", "cherry"]
upper_words = [word.upper() for word in words]

# 字典推导式
names = ['Bob','Tom','alice','Jerry','Wendy','Smith']
# 将列表中各字符串值为键，各字符串的长度为值，组成键值对
newdict = {name:len(name) for name in names}

# 集合推导式
data = ['Bob','123','Tom','ab123','alice','123abc','Jerry','456','Wendy','554','Smith']
# 筛选列表中的数字字符串
newset = {n for n in data if n.isdigit()}
```

-  推导式的优点
	- 简洁高效 推导式允许在一行代码中完成复杂的生成操作，避免了使用显式的循环和临时变量的繁琐过程。可以大大减少代码量，并提高编码效率。
	- 可读性好 推导式使用简洁的语法，将迭代、条件判断和表达式结合在一起，使得代码更加紧凑和易于理解。它提供了一种清晰、直观的方式来表达列表生成的逻辑，使得代码更加可读性强，降低了出错的可能性。
	- 灵活性强 推导式非常灵活，可以根据需要添加条件判断、多个迭代变量和嵌套结构，以满足不同的需求。这使得推导式适用于各种场景，从简单的数据转换到复杂的筛选和操作，都可以通过简单而直观的语法实现。