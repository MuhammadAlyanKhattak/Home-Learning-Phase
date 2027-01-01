[[Day 20 (20-31-26)]]
So how to bring input to so i can do calculations on it :
1: Take input from user on loop until its empty space and then save it as string why not int because if u press enter on int the loop wont stop because int != 0 , so make it string and that u cant do 10 20 , format at int but u can at string it just possible on string so now u have all the lets say input on a list at string format now what ?
2: u will take it and now to do calculations u have to convert it into int ofc but then what u have to seperate both first one second one like 10 and 20 and store it in lets say input_one_excecize = 20 and input_one_grade = 10 , so now its seperate and now u acn do if grade var < 10 fail and excercise = 20 // 10 = 1 so what i understand is  u will perform seperate calculations on both whih are identical for every input and then u will add both
3: we would need the sum of character which will come by adding every both one calcualted one and then all that

so what my point is seperate both into differnt variable and seperate each of input into a seperate variable and so its like  3 seperation first u seperate the both grade and excercise and then u also categorize them as input_one and then at the end u give input_one a answer calcaulted by both which will be summmed and all that just for now create on loop a variable for every two str conver into int and make a new variable so
def value :
numbers = ["10 30" , "20 30" , "15 70" , "11 30"]

now  def value have the value return as numbers list as u can see above
now that value
is given to another function lets say
def strtoint
its main function is just converting and cleaning it up which means
first
it split both and convert into int
so
grades = 10
exercise = 30
and then on a loop do it for every increase index
seperate both and give it a unique same template number idk how i acn do it change the name like
grades_one = 10
exercise_one = 30
naah this is too messy i cant have every named what if its 200 inputs now what i will have 200 time this so what can be the fix can it be do the calculation on one
like and then sum it up but its too variable why
because see what happens if its converted

Functions =
string_user_input = defvalue()
defstrtoint(string_user_input)
**Steps :**

**1: grades =**
if grades < 10 = Fail , so put them in 0 no matter if exercise is make it above 15 they are 0
if grades => 10 = normal and exercise anything = continue
so now grades part is done lets say simply its = 11
2 conditions for grades itself as i can see
grades =11

**2: exercise =**
exercise = 30//10  = 3 , if it was for example 37/10 it would be always rounded so its 3 not 3.something  that will happen for every digit no matter what no condition

exercise = 3

**3: sum =**
grades + exercise , so 11 + 3 = 13

**4: total_number_of_numbers =**
total_number_of_numbers = len(string_user_input)

**5: pass_percentage :**
 pass percentage =
 total_number_of_items = 4
 if exam points > 10 :
 PASS POINTS += 1
 pass_points = 3
 (3 / 4) × 100 = **75%**

**6: avg :**
sum of all numbers / total count of numbers


we have 4 variables for now i think this will be enough to know
oh wow now its 5 variable anyways


that will give us pass percentage avg and passing and grade i think we need it thats all but edge cases we will know while coding and modify later but the challange is this
we have took the input from user thats done we also converetd it into a list and string now
i have questions ?
so we take one string at one time lke
10 30
we seperate both
we convert into int and split
perform all calculations and now we have all the values
all 4 variables
u know what lets do it for one only one after that the main challange will be somehow doing it for all and after doing it for all having them seperate

so we can get  a sum of it thats how we know the

we have now too much shit to juggle at one time first of all all inputs then on top of that i am suppose to for indivudal one seperate their grades apply conditions then apply exercise conditions and then get the sum then total number of numbers i can do all this then we need pass percentage forwhich we need sum of all items that means i need the sum stored somewhere and after that i am done i think naah i realized i need another vairable lol :)

**Thing i discovered that will help :**
well i think there are two parts first is **indvidual level right and then a collective version**
Individual level :
grades
exercise
sum


Collective Version :
total_number_of_numbers
pass_percentage
avg

definition of each
Individual level :
it simple means u can take one index of string_user_input[0]
which equal
"10 30"
now u do
split and int shit syntax look it up


1: grades = 10
2: exercise =  30

now u do this
exercise = 30 // 10 = 3

now u have
grades = 10
exercise = 3

now u do
sum = grades + exercise , so 10+3=13
see how individual shit is done now u have  3 values see u did not do the logical condition of if grades < 10 its in 0 if => 10 and sum <= 14 u are 1 if not 0 that will happen later in function this mean

we will need these 3 info for all inputs there is no other thing
like


###### **Collective level :**
total_number_of_numbers =  u cant perform it on one value it require all numbers to know
pass_percentage = u have to know the 0 of all context to know the fuck is happening
avg = sum of all numbers / total count of numbers
see the pattern how do u know sum of all numbers when u sum all not individual level
and total  number comes from there too


this mean we need the context of everythign
at one place
bcz a 10 to 14 grade can be pass or fail u say how
because it says
exam points + exercise points = 0 to 14    : grade = 0 (i.e=fail)
There is also an exam cutoff threshold. If a student received less than 10 points from the exam, they automatically fail the course, regardless of their total number of points.

see it say this this mean
even if they have 11 to 14 points but if its all carried by exercise points its failed and 0
but if its 11 to 14 points and grades < 10 : then its fail even if its same points
u ask what if both combined < 10  then its fail why because its simple if combining both gives
< 10 it means obviously grade ppints are below 10

so see now these are all conditiond and they will certainly give me the output as desired tho there can be edge cases i wanna start coding but i have some confusions

the string have came but now what

ofc i can do the individual level but i am confused how much function it need how much it should each add

lets see ofc individual level first then collective later right
we need from each list this
###### **individual**

exam_points
exercise
sum
passing_state
grade

######
we will know it by putting a condition right there
 this thing is easy but then what ?
 now i need for everyone like then after that
 i can take like sum etc all that
u know what lets perform individual one on only one number
then we can think about rest because atleast solving some is better than none by the time i code this i would have clean grade int and also exercise and also their passing state in boolean and also their sum so lets code in one function for only one thats it nothing complex

dso i kinda coded individual level =
==code==
Exam points and exercises completed:10 50
Exam points and exercises completed:
[10, 5, 15, True]

now at collective level
now what do i know this for all ?? for all inputs
after then that what ??
idk i now have to code the collective level

###### wait i am comming close to the solution maybe ?
| exam points + exercise points | grade         |
| ----------------------------- | ------------- |
| 0–14                          | 0 (i.e. fail) |
| 15–17                         | 1             |
| 18–20                         | 2             |
| 21–23                         | 3             |
| 24–27                         | 4             |
| 28–30                         | 5             |
FUNCTION NAME =
def individual(string_user_input)
###### individual level solution :
i can make on loop and just for example grades
i can make a list of
t**otal_number_of_numbers** =   len(user_input)
user_input = ["15 87", "10 55", "11 40", "4 17"]
exam_points = [15 , 10  , 11 ,  4]
exercises = [ 8, 5 , 4  , 1 ]
numbers_sum = [23 , 15 , 15 , 5 ]
grade =[3 , 1 ,1 , 0]

**formulas :**
 exercises  =  30

now u do this
exercise = 30 // 10 = 3


first of all with this u have to do user_input[2] now paste [2] into any point u want boom u have that value , this may still not work tho then its again hours of work tbh but this must work only complex part is going back to the what it refer to but it should be simple i must always have


some help from ai



Your math is actually working (**2 out of 3 passed** is `66.666...%`)—the only issue is that the test expects **one decimal place** (`66.7`), not the full float.
Format it to one decimal place in your `print()` statement using **`:.1f`**:

python

```
print(f"Pass percentage: {pass_percentage:.1f}")
```

Use code with caution.
###### collective level solution :
we gonna use individual level for it  and see how collective one will use it =

 **passing_state** = total_number_of_numbers
for i in exam_points :
if i < 10 :

passing_state = passing_state - 1

sum_of_all_numbers =  sum(numbers_sum)


 **points_avg** = sum_of_all_numbers / total_number_of_numbers

 **pass_percentage** = (passing_state  / total_number_of_numbers) * 100





i think now i have a idea what to make ofc i dontknow how much function but after this i think finall yi solved it lets start coding


we gonna take all the values of thes three and perform math and see does it work
total_number_of_numbers  even looking at it now i think i have found the solution let me solve it by math so we know for sure if collective is  also solved i think i have found the solution tho idk if i want two functions for it or one i think one because we need 6 variables from individual for collective to work  above is the solution |

###### while solving the solution opinions :
yoo collective level and individual must be in same function aint no way i  can pass that must variable from one to another and for now i dont see any need


gotta hve differnt function for print i guess idk  beacuse idk it will require so much data to transfer i aint doing all tht shit lemme try on same function

i dont like string manipulation at all fuck that shit idk its too hard front endy like i have done the hard shit why i gotta do this shit just general stuff observed

almos all done only this shit remains

  5:
  4:
  3: *
  2:
  1: **
  0:

  this printing part i have know what belong to what tho this is sucha  its like hiding in plain sight problem its kind simple but i just cant remember it

idk a fucking loop ?
first index go
if any of 5 make 5 condition add
    star to that string ?
idk tomorrow this is the last puzzle thats it


for i in numbers_sum
if i ==  5
i_five  = i_five + i_five

print(f"   5: i_five)


default all variables
i_five = ""
i_four = ""
i_three = ""
i_two = ""
i_one = ""
i_zero = ""


what if i put a loop
where i take the sum
and for eg 5
so what i will do is
for i in sum
if i == 5
i_five = i_five  + *
so if its 5 three time now
i have ***
so now i can do print(f "  5 : {i_five}")

if no ifive ther is nothing if ther ar thee like this itn print then repeat for all i just one one loop and then this fixed fuck yes idk if it work or not let me try delaying me sleep for it tho finish this fuck  sleeping after solving this fuck until the tester give error then i am sleeping


if i == 4



i i== 3


if i == 2


if i == 1


i i == 0
###### extra shit :


WELLL I DISCOVER grade is also individual there goes another indivdual


passing_state =
i can perofrm their formulas so its in right
now its individual and also collective and then u can say grades[0] = user_input[0]

this way user[input] array always same to grades
and i can do it for true false everything all 4 individual values
and now i am left with all individual values in this kinda rather confusing form buts its there
but then what
how can the avg come s?






grades = 10
exercise = 30
both calcualted and all conditions
grades = if grades < 10 = fail else pass
exercise = 30//10 = 3
input_one = 10 +  3 = 13


grades = 10
exercise  = 3
input_one =  13

#### after solving problem (things i observed / learned / theories):
**1:** i also catch alot of edge cases while writinc code that wasnt ther i already predicted in my pseudo code there will be and there were  did alot of debuggine meaning the  automated test gave me the errors my problem was givinv and i fixed it
==🟠**2:**== == my model use a concept / theory i made my own individual and collective level if it wasnt even applied in the code itself it help me understood kind everything is based on that let me explain properly in practical term what it mean :
Suppose a professor has 10 student exam to check and then find out avg passing rate and avg marks .
There would be steps to it
HE will take one exam check it and then get the final marks of it maybe the % of his work sum of questions and wheter he failed or passed
He will do this for every individual paper until are 10 are done now he will use all indvidual info of each exam to get total avg passing rate etc

see what u notice the one exam is individual and all together are collective collective require all material and individual one individual refer to one exam meaning u only need one part to do stuff some part that is total marks of one exam sum and pass just like my one and then u do it to every individual one until its done for all just like my code did not u then compare it all to build stats thats was my model i did not think of this practical example at all while building it i naturally parted it because i was like what can i do with just one input info and i naturally made it and then i think about if i was explaining to a room full of student how would i showcase this probelm how i solved and this is how i will showcase it for eg this is what practical example i came up with maybe this all exist someone made this and i somehow made it myself from scratch




