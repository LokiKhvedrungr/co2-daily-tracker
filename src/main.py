import json
from datetime import date
from pathlib import Path

# File to store all your daily results (history.json
DATA_FILE = Path('data/history.json')

def load_history():
    """Load previous results from the JSON file (if it exists)"""
    if DATA_FILE.exists():
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {} # return empty dictionary if no file yet

def save_history(history):
    """Save today's result to the JSON file"""
    DATA_FILE.parent.mkdir(exist_ok=True) # create 'data' folder if needed
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

def calculate_and_show():
    """Main function: ask questions, calculate CO2, save and show result"""
    today = date.today().isoformat() # get today's date like 2025-03-06

    print('🌍 Hey there, sunshine! Let\'s calculate how much CO₂ you breathed today 🩶\n')
    car_hours = float(input('1. How many hours did you travel by car or bus today? (0 if you walked/biked): ') or 0)
    shower_minutes = float(input('2. How many minutes did you take a hot shower today? : ') or 0)
    ac_hours = float(input('3. How many extra hours was the AC or heater on today? : ') or 0)
    plastic_items = float(input('4. How many single-use plastic items (bags/bottles) did you ue today?: ') or 0)
    flights = float(input('5. Any flights today? (0 = no, 1 = short flight): ') or 0)

    co2_car = car_hours * 12
    co2_shower = shower_minutes * 0.5
    co2_ac = ac_hours * 1.5
    co2_plastic = plastic_items * 0.2
    co2_flights = flights * 300

    total_co2 = round(co2_car + co2_shower + co2_ac + co2_plastic + co2_flights, 1)

    history = load_history()
    history[today] = total_co2
    save_history(history)

    print('\n' + '='*50)
    print(f'🥳 Today you breathed: {total_co2} kg CO₂')

    # === NEW REALISTIC CO₂ RANGES AND HEALTH AND HEALTH IMPACT PARAGRAPHS ===
    if total_co2 < 8:
        print('🌟 PLANET HERO LEVEL (<8 kg)\n'
              'Your super-low footprint is actively helping limit global warming to 1.5°C. '
              'This means fewer extreme heat waves, cleaner air, and reduced risk of heat-related illnesses '
              'and respiratory diseases for you and million of people. You\'re protecting your own future health '
              'and giving the next generation a chance to breathe easier. Amazing job!')

    elif total_co2 < 12:
        print('💚 ECO WARRIOR LEVEL (8-12 kg)\n'
              'You\'re already below the global average and on the path to the 1.5°C target. '
              'Every kg you save helps slow climate change, which the WHO links to fewer cases of '
              'malaria, dengue, and air-pollution-related heart and lung problems. '
              'Ypur choice are creating real health benefits for your community right now.')

    elif total_co2 < 18:
        print('🌱 BALANCED LEVEL (12-18 kg)\n'
              'You\'re right around the current world average - a solid starting point. '
              'Reducing even a little more will help decrease the 250,000 additional deaths per year '
              'that climate change is protected to cause (WHO data). '
              'You\'re already contributing to better air quality and fewer extreme weather events that affect everyone\'s wellbeing.')
    
    elif total_co2 < 25: 
        print('🦴 ROOM FOR IMPROVEMENT (18-25 kg)\n'
              'You\'re a bit above average, but small changes make a big difference. '
              'According to IPCC reports, lowering your daily footprint helps reduce the risk of '
              'heat stress, foog shortages, and mental health impacts from climate anxiety. '
              'You\'re one step away from joining the Eco Warrior level - your body and planet will thank you!')
        
    else:
        print('🔥 HIGH IMPACT LEVEL (>25 kg)\n'
              'You\'re in the range typical for many in developed countries. '
              'High personal footprints contribute to the climate crisis that the IPCC links to '
              'more frequent heatwaves, flooding, and spread of diseases. '
              'The great news? Every single reduction you make (even 5 kg) directly lowers these risks '
              'and improve air quality, which benefits your lungs, heart, and overall energy levels.')

    #Kind tip for today
    tips = [
        'Try a shorter or cooler shower today - it saves energy and keeps your skin healthier!',
        'Turn off the AC or heater in unused rooms right now 🤍',
        'Carry a reusable bag or bottle today - one less plastic item means cleaner air for everyone!',
        'Turn off lights and unplug devices when you\'re not using them - small actions create big change! 💡',
        'Walk or cycle for short trips today - it\'s great for your body and the planet! 🚴🏻 🚶🏼‍♀️',
        'Recycle something or sort your waste today - you\'re helping keep our Earth beautiful 🩵',
        'Open windows and use natural light instead of lamps whenever you can!'
    ]        
    print('\n💡 Kind tip for today:', tips[hash(today) % 3])

    if len(history) > 1:
        print(f'\n📅 Total for all days: {round(sum(history.values()), 1)} kg CO₂')


if __name__ == '__main__':
    calculate_and_show()
    input('\nPress Enter to close...')        


              