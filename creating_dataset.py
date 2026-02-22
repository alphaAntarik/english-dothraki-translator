from sqlalchemy import create_engine, text
from sqlalchemy.engine import Connection
import random
import time
from dotenv import load_dotenv
import os
load_dotenv()

NOUN_DICT = {
    # Pronouns (Animate)
    "I": {"stem": "anha", "animacy": "A"},
    "You": {"stem": "yer", "animacy": "A"},
    "He": {"stem": "me", "animacy": "A"},
    "She": {"stem": "me", "animacy": "A"},
    "They": {"stem": "mori", "animacy": "A"},
    "We": {"stem": "kisha", "animacy": "A"},
    
    # Animate Nouns
    "king": {"stem": "khal", "animacy": "A"},
    "queen": {"stem": "khaleesi", "animacy": "A"},
    "rider": {"stem": "dothrak", "animacy": "A"},
    "warrior": {"stem": "mahrazh", "animacy": "A"},
    "wolf": {"stem": "zahhak", "animacy": "A"},
    "hunter": {"stem": "fonak", "animacy": "A"},
    "maiden": {"stem": "chiori", "animacy": "A"},
    "lord": {"stem": "vezh", "animacy": "A"},
    "elder": {"stem": "graddor", "animacy": "A"},
    "wanderer": {"stem": "ifak", "animacy": "A"},
    "child": {"stem": "yalli", "animacy": "A"},
    "stranger": {"stem": "rhaesh", "animacy": "A"},
    "hawk": {"stem": "lajak", "animacy": "A"},
    "serpent": {"stem": "zheana", "animacy": "A"},
    "chieftain": {"stem": "khal", "animacy": "A"},
    "slave": {"stem": "tokik", "animacy": "A"},
    "bloodrider": {"stem": "qoy", "animacy": "A"},
    "messenger": {"stem": "assokh", "animacy": "A"},
    "priest": {"stem": "qora", "animacy": "A"},
    "beast": {"stem": "jano", "animacy": "A"},
    "falcon": {"stem": "lajak", "animacy": "A"},
    "dragon": {"stem": "zhavorsa", "animacy": "A"},
    "river": {"stem": "ashefa", "animacy": "A"},
    "enemy": {"stem": "vezhven", "animacy": "A"},
    "eagle": {"stem": "laz", "animacy": "A"},
    "mother": {"stem": "m'anna", "animacy": "A"},
    "father": {"stem": "ave", "animacy": "A"},
    "friend": {"stem": "shierak", "animacy": "A"},

    # Inanimate Nouns
    "sea": {"stem": "ahesh", "animacy": "I"},
    "horse": {"stem": "hrazef", "animacy": "I"}, # Note: Hrazef is Inanimate
    "moon": {"stem": "jalan", "animacy": "I"},
    "sun": {"stem": "shekh", "animacy": "I"},
    "storm": {"stem": "vazh", "animacy": "I"},
    "night": {"stem": "jano", "animacy": "I"},
    "village": {"stem": "vilajer", "animacy": "I"},
    "fire": {"stem": "vorsa", "animacy": "I"},
    "mountain": {"stem": "vroz", "animacy": "I"},
    "sky": {"stem": "asavva", "animacy": "I"},
    "shadow": {"stem": "aozar", "animacy": "I"},
    "wind": {"stem": "khelek", "animacy": "I"},
    "sword": {"stem": "arakh", "animacy": "I"},
    "blade": {"stem": "arakh", "animacy": "I"},
    "shield": {"stem": "hake", "animacy": "I"},
    "crown": {"stem": "koros", "animacy": "I"},
    "blood": {"stem": "qoy", "animacy": "I"},
    "forest": {"stem": "rhaggat", "animacy": "I"},
    "spirit": {"stem": "zhor", "animacy": "I"},
    "camp": {"stem": "vezhven", "animacy": "I"},
    "light": {"stem": "diwel", "animacy": "I"},
    "darkness": {"stem": "aozar", "animacy": "I"},
    "flame": {"stem": "vorsa", "animacy": "I"},
    "heart": {"stem": "chek", "animacy": "I"},
    "throne": {"stem": "serj", "animacy": "I"},
    "desert": {"stem": "athar", "animacy": "I"},
    "stone": {"stem": "chey", "animacy": "I"},
    "sand": {"stem": "hosh", "animacy": "I"},
    "tent": {"stem": "okre", "animacy": "I"},
    "star": {"stem": "qel", "animacy": "I"},
    "oath": {"stem": "asqoyi", "animacy": "I"},
    "spear": {"stem": "shera", "animacy": "I"},
    "whisper": {"stem": "qiyalar", "animacy": "I"},
    "caravan": {"stem": "jano", "animacy": "I"},
    "battlefield": {"stem": "qorar", "animacy": "I"},
    "gate": {"stem": "qora", "animacy": "I"},
}

# VERBS: Key is English verb, Value is {Dothraki Stem, Stem Type (at/lat)}
VERB_DICT = {
    # at-stem verbs (ending in 'at' in the infinitive)
    "see": {"stem": "tih", "type": "at"},
    "find": {"stem": "friz", "type": "at"},
    "know": {"stem": "nes", "type": "at"},
    "love": {"stem": "fin", "type": "at"},
    "speak with": {"stem": "jesh", "type": "at"},
    "fear": {"stem": "arrokh", "type": "at"},
    "remember": {"stem": "vineser", "type": "at"},
    "forget": {"stem": "athzhil", "type": "at"},
    "defend": {"stem": "rakkh", "type": "at"},
    "conquer": {"stem": "emrasol", "type": "at"},
    "break": {"stem": "assamv", "type": "at"},
    "build": {"stem": "kovar", "type": "at"},
    "destroy": {"stem": "addriv", "type": "at"},
    "honor": {"stem": "athchom", "type": "at"},
    "protect": {"stem": "rakh", "type": "at"},
    "wound": {"stem": "annith", "type": "at"},
    "strike": {"stem": "addriv", "type": "at"},
    "command": {"stem": "hast", "type": "at"},
    "trust": {"stem": "lokat", "type": "at"},
    "guard": {"stem": "rakk", "type": "at"},
    "bless": {"stem": "vos", "type": "at"},
    "curse": {"stem": "vezhak", "type": "at"},
    "touch": {"stem": "m'es", "type": "at"},
    "sing to": {"stem": "vov", "type": "at"},
    "fight": {"stem": "addriv", "type": "at"},
    "walk beside": {"stem": "jesh", "type": "at"},
    "kneel before": {"stem": "driv", "type": "at"},
    "raise": {"stem": "vezhven", "type": "at"},
    "share": {"stem": "khor", "type": "at"},
    "hunt": {"stem": "fon", "type": "at"},
    "call upon": {"stem": "athos", "type": "at"},
    "forgive": {"stem": "qaz", "type": "at"},
    "stand before": {"stem": "driv", "type": "at"},
    "wait for": {"stem": "driv", "type": "at"},
    "betray": {"stem": "addriv", "type": "at"},
    "dream of": {"stem": "vaf", "type": "at"},
    "heal": {"stem": "koal", "type": "at"},

    # lat-stem verbs (ending in 'lat' in the infinitive)
    "seek": {"stem": "kaveri", "type": "lat"},
    "hate": {"stem": "frakha", "type": "lat"},
    "ride": {"stem": "dothra", "type": "lat"},
    "follow": {"stem": "emma", "type": "lat"},
    "burn": {"stem": "vorzi", "type": "lat"},
    "cross": {"stem": "qora", "type": "lat"},
    "serve": {"stem": "hazi", "type": "lat"},
    "doubt": {"stem": "fichi", "type": "lat"},
    "watch": {"stem": "fati", "type": "lat"},
    "challenge": {"stem": "qora", "type": "lat"},
}

# ADJECTIVES: Key is English adjective, Value is Dothraki Stem
ADJ_DICT = {
    "brave": "haj",
    "lonely": "vil",
    "ancient": "ershe",
    "swift": "dikh",
    "dark": "ao",
    "golden": "hoshor",
    "fearful": "arrokh",
    "hidden": "leil",
    "mighty": "vezhven",
    "silent": "chak",
    "forgotten": "rhae",
    "wild": "ivezh",
    "restless": "jesh",
    "eternal": "athzar",
    "cold": "fish",
    "fiery": "vorsi",
    "wise": "vila",
    "cruel": "mel",
    "gentle": "erin",
    "fierce": "verven",
    "bold": "vez",
    "bleeding": "qiya",
    "sacred": "qoth",
    "lost": "leil",
    "wandering": "ifas",
    "burning": "vorzi",
    "silver": "khesh",
    "stormborn": "vazhet",
    "unbroken": "assar",
    "frozen": "fish",
    "tired": "dija",
    "weary": "dija",
    "broken": "assamv",
    "iron": "khali",
    "faithful": "loki",
    "nameless": "athchomar",
    "strong": "graddor",
    "jeweled": "m'athir",
    "scarred": "zhor",
    "shadowed": "aozar",
    "endless": "jesh",
    "grieving": "hazi",
    "merciless": "vezh",
    "bloodstained": "qiy",
    "cursed": "vezhak",
    "honored": "athchom",
    "radiant": "vorsa",
    "vicious": "vezh",
    "fallen": "emra",
    "young": "anni",
    "clever": "vaf",
    "timeless": "vezh",
    "dreadful": "arrokh",
    "fearless": "haj",
    "unyielding": "vezh"
}






# ADVERBS: English word, Dothraki Stem (Adverbs often get -i in Dothraki)
ADVERB_DICT = {
    "quickly": "dikh", "fiercely": "mahrazh", "quietly": "chak", "always": "athdav",
    "never": "athzhil", "slowly": "yalli", "loudly": "vov", "bravely": "haj",
    "suddenly": "assamv", "patiently": "lokat", "closely": "m'es", "sadly": "hazi",
    "happily": "vos"
}

# LOCATIVES: English prepositional phrase and the Locative Suffix
# This uses a simple noun (like 'village' or 'mountain') as the locative object.
LOCATIVE_PREP_DICT = {
    "in the": "aan",         # Locative suffix
    "on the": "aan",
    "near the": "aan",
    "behind the": "aan",
    "before the": "aan",
    "around the": "aan",
}

# Connection details
DATABASE_URL = os.getenv('DATABASE_URL')
TABLE_NAME = os.getenv('TABLE_NAME')
TOTAL_SENTENCES = int(os.getenv('TOTAL_SENTENCES'))
BATCH_SIZE = int(os.getenv('BATCH_SIZE') )   
# --- Refactored Word Lists for Better Sentence Structure and Sanitization ---
ENGLISH_PRONOUNS = ["I", "You", "He", "She", "They", "We"]

# Apply strip() to all keys upon list creation for robust lookup
CLEAN_NOUN_KEYS = [k.strip() for k in NOUN_DICT.keys()]
ENGLISH_COMMON_NOUNS = [k for k in CLEAN_NOUN_KEYS if k not in ENGLISH_PRONOUNS]

ENGLISH_SUBJECT_NOUNS = ENGLISH_PRONOUNS + ENGLISH_COMMON_NOUNS
ENGLISH_OBJECT_NOUNS = ENGLISH_COMMON_NOUNS
ENGLISH_POSSESSIVE_NOUNS = ENGLISH_COMMON_NOUNS # Cannot be pronouns for Genitive structure
ENGLISH_LOCATIVE_NOUNS = ENGLISH_COMMON_NOUNS

ENGLISH_VERBS = [k.strip() for k in VERB_DICT.keys()]
ENGLISH_ADJECTIVES = [k.strip() for k in ADJ_DICT.keys()]
ENGLISH_ADVERBS = [k.strip() for k in ADVERB_DICT.keys()]
ENGLISH_LOCATIVE_PREPS = [k.strip() for k in LOCATIVE_PREP_DICT.keys()]


# --- 2. Dothraki Translation Logic (COMPLEX) ---

def translate_complex_sentence(subj_adj, subj_noun, poss_adj, poss_noun, adverb, verb, obj_adj, obj_noun, loc_prep, loc_noun):
    """
    Generates a long English sentence and translates it to a complex Dothraki structure.
    English Structure: The [Subj Adj] [Subj Noun] of the [Poss Adj] [Poss Noun] [Adverb] [Verb] the [Obj Adj] [Obj Noun] [Loc Prep] [Loc Noun].
    """

    # --- 1. English Construction ---
    # Simplified English structure for readability, handling pronouns if needed
    
    # Subject Block
    subj_block = f"{subj_adj.lower()} {subj_noun.lower()}"
    if subj_noun not in ENGLISH_PRONOUNS:
         subj_block = f"the {subj_block}"
    
    # Possessive Block
    poss_block = f"of the {poss_adj.lower()} {poss_noun.lower()}"
    
    # Object Block
    obj_block = f"the {obj_adj.lower()} {obj_noun.lower()}"
    
    # Locative Block
    loc_block = f"{loc_prep.lower()} {loc_noun.lower()}"

    # Final English Sentence
    english_sentence = f"{subj_block} {poss_block} {adverb.lower()} {verb.lower()} {obj_block} {loc_block}."
    english_sentence = english_sentence[0].upper() + english_sentence[1:]

    # --- 2. Dothraki Translation ---
    
    try:
        # a. Subject Noun (Nominative Case) - Stem only
        doth_subj_stem = NOUN_DICT.get(subj_noun)['stem']
        
        # b. Possessive Noun (Genitive Case) - Stem + '-i'
        doth_poss_stem = NOUN_DICT.get(poss_noun)['stem']
        doth_poss_genitive = doth_poss_stem + 'i'
        
        # c. Subject Adjective (Nominative Case) - Stem only
        doth_subj_adj = ADJ_DICT.get(subj_adj)

        # d. Adverb - Stem + '-i' (Standard adverb suffix)
        doth_adverb_stem = ADVERB_DICT.get(adverb)
        doth_adverb = doth_adverb_stem + 'i'
        
        # e. Verb (3rd Person Singular Present Tense)
        verb_data = VERB_DICT.get(verb)
        verb_stem = verb_data['stem']
        verb_type = verb_data['type']
        doth_verb = verb_stem + ('a' if verb_type == 'at' else 'i')
        
        # f. Object Noun (Accusative Case) - Stem + Animacy Suffix
        obj_data = NOUN_DICT.get(obj_noun)
        obj_stem = obj_data['stem']
        obj_animacy = obj_data['animacy']
        doth_object = obj_stem + 'es' if obj_animacy == 'A' else obj_stem
            
        # g. Object Adjective (Accusative Case) - Stem + '-is'
        doth_obj_adj = ADJ_DICT.get(obj_adj) + 'is'
        
        # h. Locative Noun (Locative Case) - Stem + '-aan'
        loc_suffix = LOCATIVE_PREP_DICT.get(loc_prep)
        doth_loc_stem = NOUN_DICT.get(loc_noun)['stem']
        doth_locative = doth_loc_stem + loc_suffix

        # i. Dothraki Word Order: Subj + Poss (Gen) + Subj Adj + Adverb + Verb + Obj (Acc) + Obj Adj (Acc) + Loc
        dothraki_sentence = (
            f"{doth_subj_stem} {doth_poss_genitive} {doth_subj_adj} {doth_adverb} {doth_verb} "
            f"{doth_object} {doth_obj_adj} {doth_locative}."
        )
        
        # Capitalize the first word of the Dothraki sentence
        dothraki_sentence = dothraki_sentence[0].upper() + dothraki_sentence[1:]

        return english_sentence, dothraki_sentence

    except KeyError as e:
        # Re-raise the KeyError with better context for the main loop
        raise KeyError(f"Data lookup failed during complex translation: {e}")



def initialize_database(engine, table_name):
    """
    Creates the table if it does not exist.
    """
    print(f"Attempting to connect to database at: {engine.url}")
    
    # Define the table schema using SQL DDL
    create_table_sql = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        id INT AUTO_INCREMENT PRIMARY KEY,
        english_sentence TEXT NOT NULL,
        dothraki_sentence TEXT NOT NULL
    );
    """
    with engine.connect() as connection:
        try:
            connection.execute(text(create_table_sql))
            connection.commit()
            print(f"Table '{table_name}' checked/created successfully.")
        except Exception as e:
            print(f"Error creating table: {e}")
            raise

def generate_and_store_data(engine, table_name, total_sentences, batch_size):
    """
    Generates sentences in batches and inserts them into the MySQL database,
    using the new complex translation function.
    """
    start_time = time.time()
    
    # Prepare the list of keys for random selection
    subj_adj_list = ENGLISH_ADJECTIVES
    subj_noun_list = ENGLISH_SUBJECT_NOUNS
    poss_adj_list = ENGLISH_ADJECTIVES
    poss_noun_list = ENGLISH_POSSESSIVE_NOUNS
    adverb_list = ENGLISH_ADVERBS
    verb_list = ENGLISH_VERBS
    obj_adj_list = ENGLISH_ADJECTIVES
    obj_noun_list = ENGLISH_OBJECT_NOUNS
    loc_prep_list = ENGLISH_LOCATIVE_PREPS
    loc_noun_list = ENGLISH_LOCATIVE_NOUNS
    
    # Buffer to hold data for bulk insertion
    data_buffer = []

    print(f"Starting generation and insertion of {total_sentences:,} complex sentences...")

    for i in range(1, total_sentences + 1):
        # 1. Randomly select words
        subj_adj = random.choice(subj_adj_list)
        subj_noun = random.choice(subj_noun_list)
        poss_adj = random.choice(poss_adj_list)
        poss_noun = random.choice(poss_noun_list)
        adverb = random.choice(adverb_list)
        verb = random.choice(verb_list)
        obj_adj = random.choice(obj_adj_list)
        obj_noun = random.choice(obj_noun_list)
        loc_prep = random.choice(loc_prep_list)
        loc_noun = random.choice(loc_noun_list)
        
        # Ensure subject, object, possessive, and locative nouns are different for variety
        unique_nouns = [subj_noun, obj_noun, poss_noun, loc_noun]
        while len(set(unique_nouns)) < len(unique_nouns) or subj_noun in ENGLISH_PRONOUNS and poss_noun in ENGLISH_PRONOUNS:
            # Re-select one until unique (This is a simplified way to ensure variety)
            if subj_noun in unique_nouns[:-1]: subj_noun = random.choice(subj_noun_list)
            if obj_noun in unique_nouns[:-1]: obj_noun = random.choice(obj_noun_list)
            if poss_noun in unique_nouns[:-1]: poss_noun = random.choice(poss_noun_list)
            if loc_noun in unique_nouns[:-1]: loc_noun = random.choice(loc_noun_list)
            unique_nouns = [subj_noun, obj_noun, poss_noun, loc_noun]


        # 2. Translate sentence using the complex function
        try:
            english, dothraki = translate_complex_sentence(
                subj_adj, subj_noun, poss_adj, poss_noun, adverb, verb, obj_adj, obj_noun, loc_prep, loc_noun
            )
            
            # 3. Add to buffer
            data_buffer.append({
                "english_sentence": english,
                "dothraki_sentence": dothraki
            })
        except KeyError as e:
             # Capture the specific KeyError from the translation function
             print(f"Skipping sentence {i} due to critical dictionary structure error: {e}")
             continue
        except Exception as e:
             # Skip if a general translation error occurs
             print(f"Skipping sentence {i} due to unexpected translation error: {e}")
             continue
        
        # 4. Check if batch size is reached
        if i % batch_size == 0:
            insert_batch_data(engine, table_name, data_buffer, i)
            data_buffer = []  # Clear the buffer

    # 5. Insert any remaining data in the buffer
    if data_buffer:
        insert_batch_data(engine, table_name, data_buffer, total_sentences, final_batch=True)
    
    end_time = time.time()
    elapsed = end_time - start_time
    print(f"\n--- Process Complete ---")
    print(f"Total Sentences Generated: {total_sentences:,}")
    print(f"Total Time: {elapsed:.2f} seconds")
    print(f"Average Rate: {total_sentences / elapsed:.2f} sentences/second")


def insert_batch_data(engine, table_name, data_buffer, current_count, final_batch=False):
    """
    Performs the bulk insertion of a single batch.
    """
    action = "Finalizing" if final_batch else "Inserting"
    print(f"{action} batch, current count: {current_count:,}...")
    
    insert_sql = text(f"""
    INSERT INTO {table_name} (english_sentence, dothraki_sentence)
    VALUES (:english_sentence, :dothraki_sentence)
    """)
    
    with engine.connect() as connection:
        try:
            # Use begin() to start a transaction for speed
            with connection.begin():
                connection.execute(insert_sql, data_buffer)
            print(f"Batch successfully inserted. Total so far: {current_count:,}.")
        except Exception as e:
            print(f"FATAL ERROR during batch insertion at count {current_count:,}: {e}")
            # Do not re-raise or the whole process will halt. Log and continue.


if __name__ == "__main__":
    try:
        # Create the engine using the provided URL
        engine = create_engine(DATABASE_URL)
        
        # Check connection and create table
        initialize_database(engine, TABLE_NAME)
        
        # Run the main generation and storage logic
        generate_and_store_data(engine, TABLE_NAME, TOTAL_SENTENCES, BATCH_SIZE)
        
    except Exception as e:
        print("\n--- A critical error occurred during setup or execution. ---")
        print("Please ensure your MySQL server is running and accessible.")
        print(f"Error details: {e}")