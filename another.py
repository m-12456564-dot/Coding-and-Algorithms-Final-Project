import streamlit as st
import base64
import os

st.set_page_config(page_title="One Piece: Escape G-5 Base", page_icon="🏴‍☠️", layout="centered")

# ==================== 🖼️ LOCAL BACKGROUND IMAGE LOADER ====================
def get_base64_of_local_image():
    possible_names = ["background.jpg", "background.jpeg", "background.PNG", "background.JPG", "background.JPEG"]
    for name in possible_names:
        if os.path.exists(name):
            with open(name, "rb") as f:
                data = f.read()
            return base64.b64encode(data).decode()
    return ""

bin_str = get_base64_of_local_image()

# ==================== 🎨 STYLING ====================
if bin_str:
    st.markdown(
        f"""
        <style>
        @keyframes fadeInUp {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        @keyframes glowPulse {{
            0% {{ text-shadow: 2px 2px 5px rgba(0,0,0,0.9); }}
            50% {{ text-shadow: 0px 0px 15px #f1b811, 2px 2px 5px rgba(0,0,0,0.9); }}
            100% {{ text-shadow: 2px 2px 5px rgba(0,0,0,0.9); }}
        }}

        .stApp, .stMain, .stAppHeader, [data-testid="stAppViewContainer"], [data-testid="stCanvas"] {{
            background-image: url("data:image/jpg;base64,{bin_str}") !important;
            background-size: cover !important;
            background-position: center !important;
            background-repeat: no-repeat !important;
            background-attachment: fixed !important;
        }}
        [data-testid="stHeader"], [data-testid="stAppViewBlockContainer"], .stMainBlockContainer {{
            background: transparent !important;
        }}
        
        [data-testid="stVerticalBlock"] > div {{
            background-color: rgba(15, 17, 23, 0.90) !important;
            padding: 24px !important;
            border-radius: 12px !important;
            margin-bottom: 12px !important;
            border: 1px solid rgba(78, 240, 224, 0.25) !important;
            box-shadow: 0px 4px 25px rgba(0,0,0,0.7) !important;
            animation: fadeInUp 0.6s ease-out forwards;
        }}
        [data-testid="stVerticalBlock"] [data-testid="stVerticalBlock"] > div {{
            background-color: transparent !important;
            padding: 0px !important;
            border: none !important;
            box-shadow: none !important;
            animation: none !important;
        }}
        p, span, label, .stMarkdown, li {{
            color: #ecf0f1 !important;
            font-size: 16px !important;
        }}
        
        h1, h2, h3, h4 {{
            color: #f1b811 !important;
            animation: glowPulse 3s infinite ease-in-out;
        }}
        div.stButton > button {{
            background-color: #12151c !important;
            color: #4ef0e0 !important;
            border: 2px solid #4ef0e0 !important;
            border-radius: 8px !important;
            padding: 12px 24px !important;
            font-weight: bold !important;
            width: 100% !important;
            transition: all 0.25s ease-in-out !important;
        }}
        div.stButton > button:hover {{
            transform: scale(1.02) !important;
            background-color: #4ef0e0 !important;
            color: #0b0d12 !important;
            box-shadow: 0px 0px 18px #4ef0e0 !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
else:
    st.markdown(
        """<style>
        .stApp, [data-testid="stAppViewContainer"] { background-color: #0d0f13 !important; }
        p, span, label, .stMarkdown { color: #e0e0e6 !important; }
        h1, h2, h3 { color: #f1b811 !important; }
        </style>""", unsafe_allow_html=True
    )

# ==================== 🛠️ INITIALIZE GAME STATE ====================
if "game_stage" not in st.session_state:
    st.session_state.game_stage = "MENU"
    st.session_state.bounty = 30000000
    st.session_state.inventory = ["⚓ Straw Hat"]
    st.session_state.rank = "C"
    st.session_state.selected_fruit = "1"
    st.session_state.alert_level = 0

# ==================== 🎒 SIDEBAR & POSTERS ====================
def render_hud():
    st.sidebar.markdown("### ☠️ 🌊 YOUR PIRATE LOG 🌊 ☠️")
    st.sidebar.metric(label="💰 YOUR BOUNTY", value=f"{st.session_state.bounty:,} Berries")
    st.sidebar.markdown(f"**🎒 YOUR BAG ITEMS:** {', '.join(st.session_state.inventory)}")
    
    alert_stars = "🚨" * st.session_state.alert_level if st.session_state.alert_level > 0 else "🟢 Safe"
    st.sidebar.markdown(f"**⚠️ BASE ALERT LEVEL:** {alert_stars}")
    st.sidebar.markdown("🗺️ ════════════════════════ 🗺️")

def render_wanted_poster(status_title, is_bad=True):
    if not is_bad:
        st.balloons()
        st.snow()
    
    poster_color = "#ebdcb9" if not is_bad else "#cfc4a5"
    border_color = "#8B5A2B" if not is_bad else "#4a3525"
    title_text = "☠️ W A N T E D ☠️" if not is_bad else "❌ G A M E   O V E R ❌"
    
    st.markdown("---")
    st.markdown(
        f"""
        <div style="background-color: {poster_color}; padding: 30px; border: 10px solid {border_color}; border-radius: 15px; text-align: center; color: #000000; box-shadow: 0 0 30px rgba(0,0,0,0.5);">
            <h1 style="color: #bf2121; font-family: 'Impact'; letter-spacing: 5px; margin:0;">{title_text}</h1>
            <p style="font-size: 25px; font-weight: bold; margin: 10px 0;">( o ☠️ o )<br>\\_______/</p>
            <h3 style="color: #333; margin:5px;">YOUR STATUS: <span style="color: #bf2121;">{status_title}</span></h3>
            <h3 style="color: #333; margin:5px;">YOUR FINAL RANK: <span style="color: #1f77b4;">【 {st.session_state.rank} 】</span></h3>
            <p style="font-weight: bold; color:#555;">YOUR SAVED ITEMS: {', '.join(st.session_state.inventory)}</p>
            <h2 style="color: #bf2121; font-family: 'Impact'; margin-top: 15px; margin-bottom:0;">DEAD OR ALIVE</h2>
            <h1 style="color: #d69e2e; font-family: 'Impact'; margin:0;">💰 {st.session_state.bounty:,} BERRIES</h1>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("---")
    if st.button("🔄 Try Again", use_container_width=True):
        st.session_state.clear()
        st.rerun()

# ==================== 🎬 MAIN GAME START ====================

st.markdown(
    """
    <div style="animation: fadeInUp 0.8s cubic-bezier(0.18, 0.89, 0.32, 1.28) forwards; text-align: center;">
        <h1 style="font-size: 2.3rem; margin-bottom: 10px;">🏴‍☠️ One Piece: Break Out of G-5 Base!</h1>
    </div>
    """, 
    unsafe_allow_html=True
)

if st.session_state.game_stage != "MENU":
    render_hud()

# ---- STAGE 1: MAIN MENU ----
if st.session_state.game_stage == "MENU":
    st.subheader("== PART 1: BREAK YOUR CHAINS ==")
    
    if os.path.exists("prison_cell.jpg"):
        st.image("prison_cell.jpg", use_container_width=True)
    
    st.write("The Marines lock you inside a dark prison cell at Base G-5. Heavy Sea-Prism Stone chains drag your hands down to the floor, stealing away all your powers.")
    st.error("The Marine boss points at you and laughs: 'Tomorrow morning, Admiral Kizaru will drag you away to the deepest level of Impel Down forever!'")
    
    st.markdown("### 🌟 【 AWAKEN YOUR SUPERPOWER 】")
    fruit_options = {
        "1": "🔮 Gum-Gum Fruit (Rubber) -> You stretch your body. Bullets bounce off your skin.",
        "2": "🔥 Flame-Flame Fruit (Fire) -> You turn into pure fire. Physical attacks pass through you.",
        "3": "🔵 Op-Op Fruit (Control) -> You create a blue ring called 'ROOM' to swap objects instantly.",
        "4": "⚡ Rumble-Rumble Fruit (Lightning) -> You turn into electricity and move faster than sound."
    }
    selected_key = st.radio("Choose your Devil Fruit power:", list(fruit_options.keys()), format_func=lambda x: fruit_options[x])
    
    st.markdown("❓ **Late at night, your guard drinks too much alcohol and passes out on his desk. You see the keys hanging from his belt loop. What do you do?**")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🟢 Use your Devil Fruit power to break out quietly", use_container_width=True):
            st.session_state.selected_fruit = selected_key
            st.session_state.game_stage = "CORRIDOR_CHOICE"
            st.rerun()
    with col2:
        if st.button("🟡 Bash your head against the door to scream for help", use_container_width=True):
            st.session_state.game_stage = "BAD_END_1"
            st.rerun()
    with col3:
        if st.button("🔴 Do nothing. Sleep and wait for Admiral Kizaru", use_container_width=True):
            st.session_state.game_stage = "BAD_END_2"
            st.rerun()

# ---- ❌ BAD ENDINGS 1 & 2 ----
elif st.session_state.game_stage == "BAD_END_1":
    st.error("You smash your own head against the heavy iron door! It makes a massive ringing sound that hurts your ears, but you don't even scratch the lock. The noise wakes up every single guard. They beat you up until you pass out and lock you inside a tight wooden box.")
    st.session_state.rank = "F (Silly Rookie)"
    st.session_state.bounty = 0
    render_wanted_poster("YOU HURT YOUR OWN HEAD / CAUGHT BY GUARDS")

elif st.session_state.game_stage == "BAD_END_2":
    if os.path.exists("kizaru.jpg"):
        st.image("kizaru.jpg", width=400)
    st.error("You give up and wait. The next morning, Admiral Kizaru arrives right on time. He smiles coldly and hits you with a light-speed laser kick. You spend the rest of your life locked up in the dark.")
    st.session_state.rank = "E (You Gave Up)"
    render_wanted_poster("YOU ARE A PRISONER FOREVER")

# ---- STAGE 2: THE CORRIDOR ----
elif st.session_state.game_stage == "CORRIDOR_CHOICE":
    st.success("🔒 You successfully break out of your metal chains!")
    fruit = st.session_state.selected_fruit
    if fruit == "1": st.info("You squeeze your rubber skin super thin and slide right out of the iron cuffs!")
    elif fruit == "2": st.info("You use a burst of hot fire to melt the locks off your hands!")
    elif fruit == "3": st.info("You whisper: 'ROOM... Shambles.' You swap the guard's key with a piece of grass on the floor!")
    else: st.info("You turn into electric sparks and glide straight through the keyhole!")

    st.write("You step quietly into a long hallway. To your left, you smell delicious food from the Kitchen. To your right, you spot the Weapon Room where the Marines hid your gear.")
    
    st.markdown("❓ **Where do you want to sneak next?**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🍖 You are starving! Sneak into the Kitchen for food!", use_container_width=True):
            st.session_state.game_stage = "KITCHEN_ROUTINE"
            st.rerun()
    with col2:
        if st.button("⚔️ You need weapons! Break into the Weapon Room!", use_container_width=True):
            st.session_state.game_stage = "ARMORY_STAGE"
            st.rerun()

# ---- ❌ STAGE 2-A: KITCHEN BAD ENDINGS ----
elif st.session_state.game_stage == "KITCHEN_ROUTINE":
    st.warning("You walk into the kitchen and grab a big plate of roasted meat. It has a strange purple glow, but you are too hungry to care, so you swallow it all down.")
    st.error("TRAP! You just ate poison! The Marine scientists made this toxic meat to kill wild sea monsters!")
    
    st.markdown("❓ **Your stomach burns like fire and you lose your strength. What do you do?**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🤮 Shove your finger down your throat to throw it up", use_container_width=True):
            st.session_state.game_stage = "BAD_END_3"
            st.rerun()
    with col2:
        if st.button("☠️ Ignore the pain and keep running forward!", use_container_width=True):
            st.session_state.game_stage = "BAD_END_4"
            st.rerun()

elif st.session_state.game_stage == "BAD_END_3":
    st.error("You try to make yourself throw up, but the poison makes your whole body shake too much. You slip on the greasy floor, smash a huge stack of plates, and the big Head Chef knocks you out with a heavy frying pan.")
    st.session_state.rank = "D- (Hungry Pirate)"
    render_wanted_poster("YOU GOT POISONED IN THE KITCHEN")

elif st.session_state.game_stage == "BAD_END_4":
    st.error("You try to run, but after ten steps the poison completely stops your heart. You fall face-first down a trash chute straight into the sewer system. What a bad way to go.")
    st.session_state.rank = "D- (Poisoned)"
    render_wanted_poster("YOU FELL INTO THE SEWER")

# ---- STAGE 3: THE WEAPON ROOM ----
elif st.session_state.game_stage == "ARMORY_STAGE":
    st.success("⚔️ You successfully raid the Weapon Room! You find your cursed dual swords and a secret Gold Treasure Map!")
    
    if "⚔️ Cursed Dual Swords" not in st.session_state.inventory:
        st.session_state.inventory.extend(["⚔️ Cursed Dual Swords", "🗺️ Gold Map"])
        st.session_state.bounty += 20000000
    
    if os.path.exists("weapons.jpg"):
        st.image("weapons.jpg", use_container_width=True)
    
    st.warning("Suddenly, you hear heavy boots sprinting outside! A big squad of Marine soldiers blocks your only exit.")
    st.markdown("❓ **You are surrounded! How do you want to handle them?**")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔥 Shoot out Conqueror's Haki to knock them all out instantly!", use_container_width=True):
            st.success("🎯 You blast red lightning from your eyes! Your mental energy hits the room like a bomb.")
            st.success("THUD! THUD! You watch every single guard drop to the floor completely unconscious. You walk right over them!")
            st.session_state.bounty += 30000000
            st.session_state.game_stage = "POWER_ROOM"
            st.rerun()
    with col2:
        if st.button("💨 Dive inside the dark wall steam pipe to bypass them!", use_container_width=True):
            st.session_state.game_stage = "STEAM_ROOM"
            st.rerun()

# ---- STAGE 3-B: STEAM PIPE ROUTE ----
elif st.session_state.game_stage == "STEAM_ROOM":
    st.warning("You scramble inside the pipe, but you quickly realize this tube carries boiling hot steam from the engine core! The heat is getting dangerous.")
    
    st.markdown("❓ **The steam burns your skin and the hatches are locked. Act in 3 seconds:**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🛡️ Use your own body to smash open the boiling valve", use_container_width=True):
            if st.session_state.selected_fruit in ["1", "2"]:
                st.success("Because your Devil Fruit power protects you from heat or hard hits, you kick the boiling pipe open safely and crash into the Generator Room!")
                st.session_state.game_stage = "POWER_ROOM"
                st.rerun()
            else:
                st.session_state.game_stage = "BAD_END_6"
                st.rerun()
    with col2:
        if st.button("⚡ Cut the fuel lines to cause a massive blast", use_container_width=True):
            st.session_state.game_stage = "BAD_END_7"
            st.rerun()

elif st.session_state.game_stage == "BAD_END_6":
    st.error("Your body cannot handle the boiling gas. The extreme steam cooks you completely inside the tube until you faint. The guards drag you back to jail.")
    st.session_state.rank = "C- (Burned)"
    render_wanted_poster("YOU GOT COOKED BY STEAM")

elif st.session_state.game_stage == "BAD_END_7":
    st.error("You rip open the fuel lines! A massive fiery explosion blows up the entire room. You destroy the base sector, but you get caught in your own blast and turn to ash.")
    st.session_state.rank = "B- (Kaboom)"
    render_wanted_poster("YOU BLEW YOURSELF UP")

# ---- STAGE 4: THE POWER GENERATOR ROOM ----
elif st.session_state.game_stage == "POWER_ROOM":
    st.subheader("== PART 2: DESTROY THE GENERATOR ==")
    st.write("You break into the main control room of Base G-5. You see giant gears turning and glowing computer screens everywhere. If you smash the terminal, you will turn off all the base lights and open the harbor gates!")
    
    if os.path.exists("onigumo.jpg"):
        st.image("onigumo.jpg", width=400)
    
    st.warning("Vice Admiral Onigumo steps out of the dark, drawing two sharp swords along with 200 elite guards! 'Stop right there, pirate scum!'")
    
    st.markdown("❓ **What is your move?**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🤜 Strike first! Smash the main power core and escape in the dark", use_container_width=True):
            st.session_state.alert_level = 3
            st.session_state.game_stage = "COURTYARD_STAGE"
            st.rerun()
    with col2:
        if st.button("Put your hands up and lie: 'I am a secret spy working for the Marines!'", use_container_width=True):
            st.session_state.game_stage = "BAD_END_8"
            st.rerun()

elif st.session_state.game_stage == "BAD_END_8":
    st.error("Vice Admiral Onigumo glares at you coldly: 'We don't hire spies who look like messy criminals.' Before you can move, his twin swords flash through the air and defeat you instantly.")
    st.session_state.rank = "F (Bad Liar)"
    render_wanted_poster("YOU GOT SLICED BY THE VICE ADMIRAL")

# ---- STAGE 5: THE MAIN COURTYARD ----
elif st.session_state.game_stage == "COURTYARD_STAGE":
    st.success("💥 BOOM!! You smash the power terminal! You plunge the entire island base into pitch blackness and run out into the rainy courtyard!")
    
    if os.path.exists("sentomaru.jpg"):
        st.image("sentomaru.jpg", use_container_width=True)
    
    st.write("Rain pours down on your face. You spot your escape ships parked just 100 yards away! But standing in your path is Sentomaru, the Marine Defense Leader, alongside three giant Pacifista robots!")
    st.error("Sentomaru waves his giant axe: 'I am the most close-mouthed man alive! I will never tell you that our robot lasers are locked onto your chest!'")
    
    st.markdown("❓ **Three glowing yellow laser dots show up right on your chest. What do you do?**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🛡️ Do not back down! Charge forward at full speed!", use_container_width=True):
            st.session_state.game_stage = "FINAL_SHOWDOWN"
            st.rerun()
    with col2:
        if st.button("🧗 Jump sideways and try to fire an old base cannon", use_container_width=True):
            st.session_state.game_stage = "BAD_END_9"
            st.rerun()

elif st.session_state.game_stage == "BAD_END_9":
    st.error("You dive towards an old cannon, but normal guns cannot stop high-tech robots. Three massive laser beams hit your back at the exact same time, blasting you into smoke.")
    st.session_state.rank = "D+ (Zapped)"
    render_wanted_poster("YOU GOT HIT BY ROBOT LASERS")

# ---- STAGE 6: THE GRAND HARBOR FINAL SHOWDOWN ----
elif st.session_state.game_stage == "FINAL_SHOWDOWN":
    st.subheader("⚓ == FINAL PART: RUN FOR THE SHIP == ⚓")
    
    # ⚔️ CHECK: Did you get your swords from the Weapon Room earlier?
    if "⚔️ Cursed Dual Swords" in st.session_state.inventory:
        if os.path.exists("victory.jpg"):
            st.image("victory.jpg", use_container_width=True)
        
        st.success("✨ YOU WIN! Because you raided the Weapon Room earlier and saved your cursed dual swords, you unleash your ultimate custom combo!")
        
        # 🍎 CUSTOM FRUIT + COMBO LOGIC BREAKDOWN:
        fruit = st.session_state.selected_fruit
        
        if fruit == "1":
            st.info("🔮 **GUM-GUM FRUIT COMBO:**")
            st.write("You bite your thumb, pump air into your bones, and launch a **Gum-Gum Elephant Gun** straight down! You bounce high up into the stormy clouds, pull out your Cursed Dual Swords, and spin downwards like a roaring propeller, slicing Sentomaru's shield to pieces!")
            
        elif fruit == "2":
            st.info("🔥 **FLAME-FLAME FRUIT COMBO:**")
            st.write("You turn into a blinding pillar of fire, letting the robot lasers pass harmlessly through your body! You draw your Cursed Dual Swords, coat the metal blades in your own blazing plasma, and launch a **Fire Fist Dual Slasher** that melts Sentomaru's massive battleaxe into hot liquid steel!")
            
        elif fruit == "3":
            st.info("🔵 **OP-OP FRUIT COMBO:**")
            st.write("You expand a giant blue dome ring over the entire harbor shouting **'ROOM!'** With a snap of your fingers, you use *Shambles* to teleport behind Sentomaru. Before his robots can aim, your Cursed Dual Swords cross in a flash, cutting his defense grid completely down with a surgical strike!")
            
        else: # Lightning
            st.info("⚡ **RUMBLE-RUMBLE FRUIT COMBO:**")
            st.write("You completely turn into a 200-Million-Volt thunderbolt, instantly teleporting right through the Pacifista laser grids! You gather pure electrical energy around your Cursed Dual Swords and unleash a **Thunder God Dragon Slash**, frying the robot circuits and sending Sentomaru flying into the sea!")

        st.write("You leap cleanly onto the main Marine flagship deck, tear down their World Government flag, and hoist your own Pirate Skull emblem. You sail away into the sea, completely free!")
        
        st.session_state.bounty = 150000000
        st.session_state.rank = "SS (Worst Generation Supernova)"
        st.session_state.inventory.append("🚢 Stolen Battleship")
        render_wanted_poster("YOU ESCAPED THE BASE! YOU ARE A LEGEND!", is_bad=False)
    
    else:
        st.error("❌ YOU LOSE! Because you chose the Kitchen or Steam Pipe route and never grabbed your weapons, you have nothing to block attacks.")
        st.write("You try to activate your Devil Fruit power, but without your cursed swords to back you up, you can't break through Sentomaru's legendary arm defense. His heavy open-palm strike hits you like a speeding train, smashing you onto the stone floor. The guards run over and clamp you back into heavy chains.")
        
        st.session_state.rank = "B- (Weaponless Capture)"
        render_wanted_poster("YOU GOT CAUGHT AT THE DOCKS / SENT TO PRISON")