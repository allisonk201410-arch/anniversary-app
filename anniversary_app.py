import streamlit as st
import time
import os
import hashlib

# 1. SETUP
st.set_page_config(page_title="our 3 years", page_icon="❤️")

# 2. THE MASTER STYLE (Set it once and forget it)
st.markdown("""
    <style>
    /* Background & Fonts */
    .stApp { background: linear-gradient(135deg, #fdfaf0 0%, #d1e9ff 100%); }
    * { font-family: 'Courier New', Courier, monospace !important; color: #2c3e50; }
    
    /* Big Titles */
    h1 { color: #1e3a8a !important; text-align: center; font-size: 50px !important; }
    
    /* The Typewriter Text - ALIGNED CLASS NAME */
    .type-text { font-size: 38px !important; text-align: center; line-height: 1.6; white-space: pre-wrap; }
    
    /* Blue Buttons */
    .stButton>button { 
        width: 100%; border-radius: 20px; border: 2px solid #3b82f6; 
        background-color: white; color: #3b82f6; font-weight: bold; 
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. THE MUSIC CORNER (Sidebar) ---
with st.sidebar:
    st.markdown("<h3 style='text-align: center; color: #1e3a8a;'>music corner :3</h3>", unsafe_allow_html=True)
    # Using your previously chosen BTS link
    st.video("https://youtu.be/62peQdQv4uo?si=hgKahONDqK7i5lOB") 

# 4. SIMPLE TYPING FUNCTION
def typewriter(text, speed=0.02):
    text_id = hashlib.md5(text.encode()).hexdigest()
    if 'typed_lines' not in st.session_state:
        st.session_state.typed_lines = set()
    
    if text_id in st.session_state.typed_lines:
        st.markdown(f"<div class='type-text'>{text}</div>", unsafe_allow_html=True)
        return

    container = st.empty()
    displayed = ""
    for char in text:
        displayed += char
        container.markdown(f"<div class='type-text'>{displayed}</div>", unsafe_allow_html=True)
        time.sleep(speed)
    
    st.session_state.typed_lines.add(text_id)

# 5. APP LOGIC
if 'page' not in st.session_state:
    st.session_state.page = "intro"

# --- INTRO PAGE ---
if st.session_state.page == "intro":
    st.title("happy 3rd year! <3")
    typewriter("i'm so happy <3 let's revisit some of our memories :3")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if os.path.exists("sticker.png"): st.image("sticker.png")
        if st.button("activate the time machine"):
            st.session_state.page = "q1"
            st.rerun()

# --- QUESTION 1 ---
# --- QUESTION 1 ---
elif st.session_state.page == "q1":
    st.title("memory #1: the non-date date")
    st.markdown("<p style='text-align:center; font-size:24px;'>where did we eat after ice skating?</p>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        # Added back the 4 options
        if st.button("we didn't eat together"): st.session_state.q1_choice = "wrong"
        if st.button("crumb cafe"): st.session_state.q1_choice = "correct"
        if st.button("chick fil a"): st.session_state.q1_choice = "wrong"
        if st.button("sci late night"): st.session_state.q1_choice = "wrong"

    if 'q1_choice' in st.session_state:
        if st.session_state.q1_choice == "correct":
            typewriter("correct! nothing was open in philly so we went back...")
            
            st.write("---")
            typewriter("memo: i didn't even care what we ate or if we did. i was just happy to be with you that night. i was so excited i couldn't sleep.")
            
            if os.path.exists("first_date.jpg"):
                # Using columns to center the image and 'width' to make it smaller
                ic1, ic2, ic3 = st.columns([1, 2, 1])
                with ic2:
                    st.image("first_date.jpg", width=350)
            
            # Added spacing before the next button
            st.write("")
            c1, c2, c3 = st.columns([1, 2, 1])
            with c2:
                if st.button("to memory #2"):
                    st.session_state.page = "q2"
                    st.rerun()
        else:
            # Feedback for wrong answers
            st.error("nope! think long lines and music :p")

# --- QUESTION 2 ---
elif st.session_state.page == "q2":
    st.title("memory #2: bad bunny diss-track")
    st.markdown("<p style='text-align:center; font-size:24px;'>he hit a...</p>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        ans = st.text_input("...", key="ans_q2", label_visibility="collapsed").lower().strip()
    
    if ans in ["home run", "home run and he made them all stunned"]:
        typewriter("correct! world class song writing")
        
        # --- THE MEMO ---
        st.write("---")
        typewriter("this is one of my favorite silly memories. i see it as an example of our synergy when we're together and our compatibility. we can have fun doing anything, or nothing, and when we're together it's almost like we can read each other's minds.")
        
        if os.path.exists("bbdiss.mp4"):
            st.video(open("bbdiss.mp4", 'rb').read())
        if st.button("to memory #3"):
            st.session_state.page = "q3"
            st.rerun()

# --- QUESTION 3 ---
elif st.session_state.page == "q3":
    st.title("memory #3: last year today")
    st.markdown("<p style='text-align:center; font-size:24px;'>what did we light our candle on last year?</p>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("cheesecake"): st.session_state.q3_choice = "wrong"
        if st.button("tiramisu"): st.session_state.q3_choice = "correct"

    if 'q3_choice' in st.session_state:
        if st.session_state.q3_choice == "correct":
            # 1. Type the message
            typewriter("expensive ass from the co-op")
            st.write("---")
            
            # 2. Add the Video
            # Change "tiramisu.mp4" to whatever your file is named!
            video_file = "tiramisu.mp4" 
            if os.path.exists(video_file):
                # Centering the video slightly using columns
                v_col1, v_col2, v_col3 = st.columns([1, 4, 1])
                with v_col2:
                    st.video(open(video_file, 'rb').read())
            
            # 3. The "Read More" button
            st.write("")
            if st.button("to the final letter"):
                st.session_state.page = "final"
                st.rerun()
        else:
            st.error("wrong!")

# --- FINAL LETTER ---
elif st.session_state.page == "final":
    st.markdown("<div class='big-anniversary-title'>on january 9th, 2023,</div>", unsafe_allow_html=True)
    
    typewriter("i wrote a note in my phone, because i liked you and i wanted to tell you but i didn't know how.", speed=0.05)
    st.write("") 

    typewriter('it reads: "okay so i think i like you, but i\'m 100% cool if u don\'t feel the same way cuz it\'s not that deep, and i don\'t expect anything. like seriously nothing has to change cuz i wouldn\'t want to make things awkward since i value our friendship. i was debating if i should tell u or not but worst case scenario: i embarrassed myself but inflated ur ego a bit and added female representation to the friend zone so i was willing to make the sacrifice cuz i\'m real like that (fingers crossed emoji)"', speed=0.05)
    st.write("")

    typewriter("i never sent that message (though it's pretty funny). i was too scared to lose you. i eventually mustered up the courage to tell you how i feel.", speed=0.05)
    st.write("")

    typewriter("as for that, i don't even want to imagine a life where i didn't ever tell you how i felt.", speed=0.05)
    st.write("")

    if st.button("read more"):
        st.session_state.page = "letter1"
        st.rerun()

# --- NEW PAGE: LETTER 1 ---
elif st.session_state.page == "letter1":
    st.markdown("<div class='letter-title'>on june 15th, 2023, I said:</div>", unsafe_allow_html=True)
    st.divider()

    st.markdown("""
        <div class='type-text'>
        honestly when I first saw you I thought you were one of the hottest people I had ever seen. you already know that story but I hope you know it's true. for a few months you were just this really hot guy who slipped from my fingertips (I later came to find out I was the one that fumbled but anyways...) and I always wondered what could've been. I found any excuse to cross paths with you and mentioned every of your appearances to my friends. it was fun and exciting, an unattainable hallway crush that would probably never turn into anything. even thought I viewed it that way, I longed for a connection with you so badly, even if it was just a platonic one, that I decided to add you to my close friends story (cuz maybe if you saw my amazing personality and humor you'd fall in love with me 🙄). 
        
        and I'm so glad I did because it led to us reconnecting. for those next few months, you increasingly became a more important part of my day, and eventually my life. at first it was a silly and exciting rush because my silly little crush was finally talking to me again, but the more I talked with you the more I realized that you were simply an amazing person. 
        
        even when we were just friends you treated me kindly and respectfully, and you went out of your way to help me or offer help when I needed it without asking for anything in return. I found out you had an amazing sense of humor and could always hold a good conversation. I also liked that we could mutually tease eachother without crossing any lines. 
        
        those were all things I loved and appreciated from you as a friend, so much so that I could've been happy not being anything more so I could at least keep you in my life. but thankfully that wasn't the case, and I've gotten to know you as a partner as well. 
        
        the transition was subtle and slow as we accustomed to this next level in our relationship. it felt innocent and youthful, like puppy love. I got butterflies around you and was too scared to ever hold eye contact for too long. I loved staring at you but looked away when you caught me looking. each milestone felt important.
        </div>
    """, unsafe_allow_html=True)

    st.write("")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("read the last one"):
            st.session_state.page = "letter2"
            st.rerun()

# --- NEW PAGE: LETTER 2 ---
elif st.session_state.page == "letter2":
    st.markdown("<div class='big-anniversary-title'>on february 11, 2025</div>", unsafe_allow_html=True)
    st.divider()

    st.markdown(f"<div class='type-text'>today, I am still filled to the brim with all of these overwhelming feelings for you. i feel everything that I did in January 9th of 2023, and June 15th of 2023, but I am luckier than I was in those days because i've had the privilege of a whole 1,095 days with you.</div>", unsafe_allow_html=True)
    st.write("")
    
    st.markdown(f"<div class='type-text'>we've had good days, bad days, fun days, chaotic days, and everything in between. but actually, I think it is a disservice to call them days. these 1,095 days have been composed of seconds spent staring into your eyes, finding warmth in your lips, letting my body relax against yours when it's time to sleep, smiles lingering on our faces from the jokes we told.</div>", unsafe_allow_html=True)
    st.write("")

    st.markdown(f"<div class='type-text'>those days were also made up of minutes, our nonsense and gossip filling the silence as we wait for the train, kisses stolen in front of the microwave as it reads 1 more minute with 23 seconds, sweaty hands clasped together on our way up the hill on a hot, humid day.</div>", unsafe_allow_html=True)
    st.write("")

    st.markdown(f"<div class='type-text'>hours also contributed to these days. hours that mischievously fly by as we talk on the phone, thousands of miles between us. hours spent arguing, but also caring for each other when sick, and making love when hungry for each other's touch. hours playing dead by daylight and hours working shoulder to shoulder, with perhaps more hours spent distracting the other.</div>", unsafe_allow_html=True)
    st.write("")

    st.markdown(f"<div class='type-text'>these seconds, minutes, and hours, have made up 1,095 days of us. such days make up 3 years of love with the person who has never given up on me or the pair of idiots that we are together.</div>", unsafe_allow_html=True)
    st.write("")

    st.markdown(f"<div class='type-text'>such years make up the life that we are building together, forever us, forever stupid. thank you for the little moments as well as the years. i am so excited to hold sweaty hands with you and enjoy what comes next.</div>", unsafe_allow_html=True)

    st.write("")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("revisit the memories"):
            st.session_state.typed_lines.clear()
            st.session_state.page = "intro"
            st.rerun()