"""
تغییرات ایجاد شده ایندغعه:
1.افزایش حجم گرید به 20 حداکثر
2.تعداد اپیزود نسبت به حجم گرید
3.افزایش تعداد موانع قابل جایگذاری
4.امکان به جواب نرسیدن بخاطر بلاک ها و دادن هشدار در این باره
5.در اخرین دور ترینینگ قابلیت این را داریم که به دو  صورت نزدیم ترین راه را به هدف پیدا کنیم
الف. به صورت رندوم
ب. به صورت دلخواه
(در مجموع 5 فانکشن جدید)
6.بهبود ساختار نوشتاری
7.شروع حالت رندوم
8.اختمال به نتیجه نرسیدن
9.قابلیت تکرار حرکت با حالت اولیه جدید
10.نوشتن شماره ستون و سطر
11.غیر قطعیت محیط
"""
# استفاده از آرایه های نامپای
import numpy as np
# استفاده از رندوم برای اکشن های تصادفی ایجنت
import random
# فانکشن های ورودی
import functions as f


#//////////////////////////////////////////////////////////////////////////////////////////////////
# چک کردن معتبر بودن یک حالت
def is_valid(state):
    r, c = state
    if r < 0 or r >= ROWS or c < 0 or c >= COLS:
        return False
    if state in BLOCK:
        return False
    return True

"""
# تعریف هر قدم یا اکشن
def step(state, action):
    r, c = state

    if action == 'up':
        next_state = (r - 1, c)
    elif action == 'down':
        next_state = (r + 1, c)
    elif action == 'left':
        next_state = (r, c - 1)
    else:
        next_state = (r, c + 1)

    # برخورد با دیوار یا مانع
    if not is_valid(next_state):
        return state, -0.2, False

    # رسیدن به حالت پایانی
    if next_state in TERMINALS:
        return next_state, TERMINALS[next_state], True

    # حرکت عادی
    return next_state, -0.04, False
"""

# انتخاب اکشن (epsilon-greedy)
def choose_action(state):
    if random.random() < epsilon:
        return random.choice(ACTIONS)
    r, c = state
    return ACTIONS[np.argmax(Q[r, c])]

#تابع قدم جدید بنا بر مدل انتقال
def step(state, action):
    r, c = state
    #قسمت غیر قطعی جدید که به محیط بستگی دارد نه به خود ایجنت
    p = random.random()
    if p < main_action:
        real_action = action
    elif p < main_action + accident:
        #تغییر تعریف اکشن ها و لیز خوردن
        real_action = left_of(action)
    else:
        real_action = right_of(action)

    if real_action == 'up':
        next_state = (r - 1, c)
    elif real_action == 'down':
        next_state = (r + 1, c)
    elif real_action == 'left':
        next_state = (r, c - 1)
    else:
        next_state = (r, c + 1)

    # برخورد با دیوار یا مانع
    if not is_valid(next_state):
        return state, -0.2, False

    # رسیدن به حالت پایانی
    if next_state in TERMINALS:
        return next_state, TERMINALS[next_state], True

    # حرکت عادی
    return next_state, -0.04, False


#دادن مقدار رندوم به موانع
def rand_ob(o,x,y):
    block = []
    TERMINALS = {
    (x-1, y-1): 1.0, #بهشت با پاداش مثبت
    (x-2, y-1): -1.0 #جهنم با پاداش منفی
    }
    for i in range(o):
        a = (random.randint(0, x-1), random.randint(0, y-1))
        while a in block or a in TERMINALS or a == (inr-1, inc-2) or a == (0,0):
            a = (random.randint(0, x-1), random.randint(0, y-1))
        block.append(a)
    block.append((x-2,y-3))
    return np.array(block)


#################################### فقط برای نمایش مسیر نهایی(جدید)
def fstep(state, action, ROWS , COLS,b):
    
    r, c = state

    if action == 'up':
        next_state = (r - 1, c)
    elif action == 'down':
        next_state = (r + 1, c)
    elif action == 'left':
        next_state = (r, c - 1)
    else:
        next_state = (r, c + 1)
    #یه جورایی این خط مثل همون فانکشن ایز-ولید هست
    if r < 0 or r >= ROWS or c < 0 or c >= COLS or (r,c) in b:
        next_state = (r,c)

    if next_state in TERMINALS:
        return next_state , True
    

    return next_state, False


def way(r, c, m , ro , co,s,b):
    state = (r, c)
    done = False
    print("Best path:")
    x = 0
    while not done or x <=m:
        print(state)


        r, c = state
        action = ACTIONS[np.argmax(Q[r, c])]
        print("agent chooses: "+ action.upper())

        state, done = fstep(state, action, ro , co,b)
        #قدمشمار
        x += 1
        #فعال شدن فلگ زد اگر به بهشت منتهی شد
        if state in TERMINALS:
            break
        if x == m:
            break
    #غیر قابل دسترسی اگر که به حداکثر قدم برسیم 
    if (not done and x>=m) :
        print("there's no way from the chosen location")
        do_continue = input("do yo want to continue and choose again?\n('y' for yes and 'n' for no)\n")
        while do_continue.lower() != "y" and do_continue.lower() != "n":
            do_continue = input("'y' or 'n'? ")
        if do_continue.lower() == 'y':
            print("***********ok then...")
            way_policy(ro,co,s,b)
        if do_continue.lower() == 'n':
            print("***********goodbye then!")
    else:
        print(f"you've reched the goal {state} in {x} moves!")
        do_continue = input("do yo want to continue and choose again?\n('y' for yes and 'n' for no)\n")
        while do_continue.lower() != "y" and do_continue.lower() != "n":
            do_continue = input("'y' or 'n'? ")
        if do_continue.lower() == 'y':
            print("***********ok then...")
            way_policy(ro,co,s,b)
        if do_continue.lower() == 'n':
            print("***********goodbye then!")



def way_policy(ROWS,COLS,s,b):
            ############انتخاب نوع قرارکیری مکان شروع(رندوم یا انتخابی) ######با استفاده از این قسمت میتونیم ترمینال ها هم انتخابی یا رنذوم بکنیم#########
        starter = input("do yo want to choose the starting point or just start randomly?\n('C' for choosing and 'R' for random)\n")
        while starter.lower() != "r" and starter.lower() != "c":
            starter = input("'c' or 'r'? ")
        #############اگر رندوم:#############
        if starter == 'r':
            x = random.randrange(0,ROWS)
            y = random.randrange(0,COLS)
            while (x,y) in BLOCK or (x,y) in TERMINALS:
                    x = random.randrange(0,ROWS)
                    y = random.randrange(0,COLS)
            print(f"*******************************\nstarting point is ({x} {y})\n*******************************")
            a = (x,y)
            s.append(a)
            ####################################################################################################################
            way(x, y,max_steps,ROWS,COLS,s,b)
        ############اگر انتخابی:#############
        elif starter == 'c':
            x = f.get_lr(ROWS)
            y = f.get_lc(COLS)
            while (x,y) in BLOCK or (x,y) in TERMINALS:
                print("unavailable location!(blocked or in the terminals!)")
                x = f.get_lr(ROWS)
                y = f.get_lc(COLS)
            print(f"*******************************\nstarting point is ({x} {y})\n*******************************")
            a = (x,y)
            s.append(a)
            ###################################################################################################################
            way(x,y,max_steps,ROWS,COLS,s,b)
        return s
###################################مدل انتقال
#تغییر مقدار اکشن ها و عمل انها در صورت تصادف
#تغییر جهت 90 درجه به چپ
def left_of(action):
    return {
        'up': 'left',
        'down': 'right',
        'left': 'down',
        'right': 'up'
    }[action]
#تغییر جهت 90 درجه به راست
def right_of(action):
    return {
        'up': 'right',
        'down': 'left',
        'left': 'up',
        'right': 'down'
    }[action]
#//////////////////////////////////////////////////////////////////////////////////////////////////


# تعریف محیط
print("-------declaring the environment-------")
inr = f.get_inr()
inc = f.get_inc()
inr, inc = f.check_s(inr, inc)

ROWS, COLS = int(inr), int(inc)

# موانع
ob = f.check_ob(inr, inc)
BLOCK = rand_ob(ob, ROWS, COLS)
BLOCK = set(map(tuple, BLOCK))
starting = []
# بهشت و جهنم
TERMINALS = {
    (ROWS - 1, COLS - 1): 1.0,
    (ROWS - 2, COLS - 1): -1.0
}

# اکشن ها
ACTIONS = ['up', 'down', 'left', 'right']
ACTION_IDX = {a: i for i, a in enumerate(ACTIONS)}

#متغیر های جدید مربوط به مدل انتقال
main_action = 0.5
#احتمال غیر قطعیت
accident = 0.25

# پارامترهای Q-learning
alpha = 0.2
gamma = 0.99
epsilon = 0.5
########################################تعداد اپیزود نسبت به فضا
if ROWS + COLS > 20:
    episodes = 30000
else:
    episodes = 15000

# Q-table
Q = np.zeros((ROWS, COLS, len(ACTIONS)))



# تمرین
max_steps = ROWS * COLS * 4
success = 0
for ep in range(episodes):
    ############################################################################################3
    state = (random.randrange(0, ROWS-1),random.randrange(0,COLS-1))
    while state in TERMINALS or state in BLOCK:
        state = (random.randrange(0, ROWS-1),random.randrange(0,COLS-1))

    if ep % (episodes/5) ==0:
        print(f"************************\nfirst state: {state} \n************************")
    step_count = 0

    while True:
        action = choose_action(state)
        next_state, reward, done = step(state, action)

        r, c = state
        nr, nc = next_state
        a = ACTION_IDX[action]

        # معادله Q-learning
        Q[r, c, a] += alpha * (reward + gamma * np.max(Q[nr, nc]) - Q[r, c, a])

        state = next_state
        step_count += 1

        if done and state == (ROWS - 1, COLS - 1):
            ######################################متغیر موفقیت رو برای این گذاشتم که اگر هیچوقت به هدف نرسیدیم, یعنی راهی به هدف نیست
            success +=1
            break
        elif done:
            break
        if step_count >= max_steps:
            break

    # نمایش هر چند اپیزود
    if ep % (episodes/5) == 0:
        print(f"\nEpisode {ep}")
        #################################
        for i in range(1):
            r = "+--"
            for j in range(COLS):
                r += f"-{j}-" if j < 9 else f"-{j}"
            print(r)
        #################################
        for r in range(ROWS):
            #عدد های هر سطر
            row = f"{r}  " if r < 10 else f"{r} "
            for c in range(COLS):
                if (r, c) in BLOCK:
                    row += " @ "
                elif (r, c) in TERMINALS:
                    row += " G " if TERMINALS[(r, c)] > 0 else " H "
                else:
                    best_action = ACTIONS[np.argmax(Q[r, c])]
                    arrow = {'up':'↑','down':'↓','left':'←','right':'→'}[best_action]
                    row += f" {arrow} "
            print(row)
        print("*************************************")

    if ep == episodes-1 and success != 0 :
        starting = way_policy(ROWS,COLS,starting,BLOCK) 
        

    elif success == 0 and ep == episodes-1:
        print("goal is unreachable!(it's blocked!)")






# سیاست نهایی
print("\nFinal Policy:")
###############################
try:
    ##############اعداد هر ستون##################
    for i in range(1):
        r = "+--"
        for j in range(COLS):
                r += f"-{j}-" if j < 9 else f"-{j}"
        print(r)
    ################################
    for r in range(ROWS):
        #عدد های هر سطر
        row = f"{r}  " if r < 10 else f"{r} "
        for c in range(COLS):
            if (r, c) in BLOCK:
                row += " @ "
            elif (r, c) in TERMINALS:
                row += " G " if TERMINALS[(r, c)] > 0 else " H "
            elif (r,c) in starting:
                ################################نقطه شروع
                row += " S "
                
            else:
                best_action = ACTIONS[np.argmax(Q[r, c])]
                arrow = {'up':'↑','down':'↓','left':'←','right':'→'}[best_action]
                row += f" {arrow} "
        print(row)
except:
    print("no goal was reached!")