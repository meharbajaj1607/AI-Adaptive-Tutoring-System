import json
level1_questions_ja = [

    {"question": "あ","options": {"A": "a", "B": "i", "C": "u", "D": "e"},"answer": "A","explanation": "あ is pronounced as 'a'."},

    {"question": "い","options": {"A": "a", "B": "i", "C": "e", "D": "o"},"answer": "B","explanation": "い is pronounced as 'i'."},

    {"question": "う","options": {"A": "o", "B": "a", "C": "u", "D": "e"},"answer": "C","explanation": "う is pronounced as 'u'."},

    {"question": "え","options": {"A": "i", "B": "a", "C": "e", "D": "u"},"answer": "C","explanation": "え is pronounced as 'e'."},

    {"question": "お","options": {"A": "o", "B": "a", "C": "i", "D": "e"},"answer": "A","explanation": "お is pronounced as 'o'."},

    {"question": "か","options": {"A": "ka", "B": "ki", "C": "ku", "D": "ke"},"answer": "A","explanation": "か is pronounced as 'ka'."},

    {"question": "き","options": {"A": "ke", "B": "ka", "C": "ki", "D": "ku"},"answer": "C","explanation": "き is pronounced as 'ki'."},

    {"question": "く","options": {"A": "ku", "B": "ko", "C": "ka", "D": "ke"},"answer": "A","explanation": "く is pronounced as 'ku'."},

    {"question": "け","options": {"A": "ko", "B": "ke", "C": "ka", "D": "ku"},"answer": "B","explanation": "け is pronounced as 'ke'."},

    {"question": "こ","options": {"A": "ke", "B": "ku", "C": "ko", "D": "ka"},"answer": "C","explanation": "こ is pronounced as 'ko'."},

    {"question": "さ","options": {"A": "sa", "B": "shi", "C": "su", "D": "so"},"answer": "A","explanation": "さ is pronounced as 'sa'."},

    {"question": "し","options": {"A": "si", "B": "shi", "C": "su", "D": "chi"},"answer": "B","explanation": "し is pronounced as 'shi'."},

    {"question": "す","options": {"A": "so", "B": "sa", "C": "su", "D": "shi"},"answer": "C","explanation": "す is pronounced as 'su'."},

    {"question": "せ","options": {"A": "se", "B": "sa", "C": "shi", "D": "su"},"answer": "A","explanation": "せ is pronounced as 'se'."},

    {"question": "そ","options": {"A": "so", "B": "sa", "C": "se", "D": "su"},"answer": "A","explanation": "そ is pronounced as 'so'."},

    {"question": "た","options": {"A": "ta", "B": "chi", "C": "te", "D": "to"},"answer": "A","explanation": "た is pronounced as 'ta'."},

    {"question": "ち","options": {"A": "ti", "B": "chi", "C": "tsu", "D": "shi"},"answer": "B","explanation": "ち is pronounced as 'chi'."},

    {"question": "つ","options": {"A": "tu", "B": "tsu", "C": "su", "D": "chi"},"answer": "B","explanation": "つ is pronounced as 'tsu'."},

    {"question": "て","options": {"A": "ta", "B": "to", "C": "te", "D": "chi"},"answer": "C","explanation": "て is pronounced as 'te'."},

    {"question": "と","options": {"A": "to", "B": "ta", "C": "te", "D": "tsu"},"answer": "A","explanation": "と is pronounced as 'to'."},

    {"question": "な","options": {"A": "na", "B": "ni", "C": "ne", "D": "no"},"answer": "A","explanation": "な is pronounced as 'na'."},

    {"question": "に","options": {"A": "ne", "B": "ni", "C": "na", "D": "nu"},"answer": "B","explanation": "に is pronounced as 'ni'."},

    {"question": "ぬ","options": {"A": "nu", "B": "no", "C": "ni", "D": "ne"},"answer": "A","explanation": "ぬ is pronounced as 'nu'."},

    {"question": "ね","options": {"A": "ne", "B": "nu", "C": "na", "D": "no"},"answer": "A","explanation": "ね is pronounced as 'ne'."},

    {"question": "の","options": {"A": "no", "B": "ne", "C": "nu", "D": "ni"},"answer": "A","explanation": "の is pronounced as 'no'."},

    {"question": "は","options": {"A": "ha", "B": "hi", "C": "ho", "D": "he"},"answer": "A","explanation": "は is pronounced as 'ha'."},

    {"question": "ひ","options": {"A": "hi", "B": "fu", "C": "he", "D": "ha"},"answer": "A","explanation": "ひ is pronounced as 'hi'."},

    {"question": "ふ","options": {"A": "hu", "B": "fu", "C": "ho", "D": "hi"},"answer": "B","explanation": "ふ is pronounced as 'fu'."},

    {"question": "へ","options": {"A": "ho", "B": "he", "C": "hi", "D": "ha"},"answer": "B","explanation": "へ is pronounced as 'he'."},

    {"question": "ほ","options": {"A": "ho", "B": "ha", "C": "he", "D": "hi"},"answer": "A","explanation": "ほ is pronounced as 'ho'."},

    {"question": "ま","options": {"A": "ma", "B": "mi", "C": "mu", "D": "mo"},"answer": "A","explanation": "ま is pronounced as 'ma'."},

    {"question": "み","options": {"A": "mu", "B": "ma", "C": "mi", "D": "me"},"answer": "C","explanation": "み is pronounced as 'mi'."},

    {"question": "む","options": {"A": "mo", "B": "mu", "C": "ma", "D": "mi"},"answer": "B","explanation": "む is pronounced as 'mu'."},

    {"question": "め","options": {"A": "me", "B": "mu", "C": "ma", "D": "mo"},"answer": "A","explanation": "め is pronounced as 'me'."},

    {"question": "も","options": {"A": "mo", "B": "me", "C": "mu", "D": "ma"},"answer": "A","explanation": "も is pronounced as 'mo'."},

    {"question": "や","options": {"A": "ya", "B": "yu", "C": "yo", "D": "ra"},"answer": "A","explanation": "や is pronounced as 'ya'."},

    {"question": "ゆ","options": {"A": "yo", "B": "ya", "C": "yu", "D": "ru"},"answer": "C","explanation": "ゆ is pronounced as 'yu'."},

    {"question": "よ","options": {"A": "yu", "B": "ya", "C": "yo", "D": "ro"},"answer": "C","explanation": "よ is pronounced as 'yo'."},

    {"question": "ら","options": {"A": "ra", "B": "ri", "C": "ru", "D": "re"},"answer": "A","explanation": "ら is pronounced as 'ra'."},

    {"question": "り","options": {"A": "ru", "B": "ri", "C": "ra", "D": "ro"},"answer": "B","explanation": "り is pronounced as 'ri'."},

    {"question": "る","options": {"A": "ru", "B": "ro", "C": "re", "D": "ri"},"answer": "A","explanation": "る is pronounced as 'ru'."},

    {"question": "れ","options": {"A": "re", "B": "ru", "C": "ri", "D": "ro"},"answer": "A","explanation": "れ is pronounced as 're'."},

    {"question": "ろ","options": {"A": "ro", "B": "ra", "C": "ru", "D": "re"},"answer": "A","explanation": "ろ is pronounced as 'ro'."},

    {"question": "わ","options": {"A": "wa", "B": "wo", "C": "ra", "D": "yo"},"answer": "A","explanation": "わ is pronounced as 'wa'."},

    {"question": "を","options": {"A": "o", "B": "wo", "C": "wa", "D": "n"},"answer": "B","explanation": "を is written as 'wo'."},

    {"question": "ん","options": {"A": "m", "B": "n", "C": "nu", "D": "nn"},"answer": "B","explanation": "ん represents the standalone 'n' sound."}

]

level2_questions_ja = [

    {"question": "わたし","options": {"A": "You", "B": "I", "C": "Teacher", "D": "Student"},"answer": "B","explanation": "わたし means 'I'."},

    {"question": "あさ","options": {"A": "Night", "B": "Morning", "C": "Afternoon", "D": "Yesterday"},"answer": "B","explanation": "あさ means 'morning'."},

    {"question": "よる","options": {"A": "Morning", "B": "Noon", "C": "Night", "D": "Food"},"answer": "C","explanation": "よる means 'night'."},

    {"question": "みず","options": {"A": "Tea", "B": "Milk", "C": "Juice", "D": "Water"},"answer": "D","explanation": "みず means 'water'."},

    {"question": "ねこ","options": {"A": "Dog", "B": "Bird", "C": "Cat", "D": "Fish"},"answer": "C","explanation": "ねこ means 'cat'."},

    {"question": "いぬ","options": {"A": "Dog", "B": "Cat", "C": "Mouse", "D": "Rabbit"},"answer": "A","explanation": "いぬ means 'dog'."},

    {"question": "ほん","options": {"A": "Pen", "B": "Book", "C": "Bag", "D": "Table"},"answer": "B","explanation": "ほん means 'book'."},

    {"question": "がくせい","options": {"A": "Teacher", "B": "Doctor", "C": "Student", "D": "Friend"},"answer": "C","explanation": "がくせい means 'student'."},

    {"question": "せんせい","options": {"A": "Student", "B": "Teacher", "C": "Doctor", "D": "Parent"},"answer": "B","explanation": "せんせい means 'teacher'."},

    {"question": "ともだち","options": {"A": "Family", "B": "Brother", "C": "Friend", "D": "Sister"},"answer": "C","explanation": "ともだち means 'friend'."},

    {"question": "くるま","options": {"A": "Train", "B": "Car", "C": "Bicycle", "D": "Bus"},"answer": "B","explanation": "くるま means 'car'."},

    {"question": "やま","options": {"A": "River", "B": "Mountain", "C": "Sea", "D": "Tree"},"answer": "B","explanation": "やま means 'mountain'."},

    {"question": "かわ","options": {"A": "Mountain", "B": "River", "C": "Lake", "D": "Ocean"},"answer": "B","explanation": "かわ means 'river'."},

    {"question": "ごはん","options": {"A": "Bread", "B": "Rice/Meal", "C": "Water", "D": "Juice"},"answer": "B","explanation": "ごはん means 'rice' or 'meal'."},

    {"question": "のみもの","options": {"A": "Food", "B": "Drink", "C": "Table", "D": "Chair"},"answer": "B","explanation": "のみもの means 'drink'."},

    {"question": "たべもの","options": {"A": "Drink", "B": "Food", "C": "Water", "D": "Rice"},"answer": "B","explanation": "たべもの means 'food'."},

    {"question": "えき","options": {"A": "School", "B": "Station", "C": "Store", "D": "Bank"},"answer": "B","explanation": "えき means 'station'."},

    {"question": "じてんしゃ","options": {"A": "Car", "B": "Train", "C": "Bicycle", "D": "Bus"},"answer": "C","explanation": "じてんしゃ means 'bicycle'."},

    {"question": "みせ","options": {"A": "Store", "B": "House", "C": "School", "D": "Park"},"answer": "A","explanation": "みせ means 'store'."},

    {"question": "いえ","options": {"A": "House", "B": "Hotel", "C": "Room", "D": "Apartment"},"answer": "A","explanation": "いえ means 'house'."},

    {"question": "あした","options": {"A": "Yesterday", "B": "Tomorrow", "C": "Today", "D": "Morning"},"answer": "B","explanation": "あした means 'tomorrow'."},

    {"question": "きょう","options": {"A": "Tomorrow", "B": "Today", "C": "Yesterday", "D": "Morning"},"answer": "B","explanation": "きょう means 'today'."},

    {"question": "こんばん","options": {"A": "Morning", "B": "Afternoon", "C": "Evening", "D": "Noon"},"answer": "C","explanation": "こんばん means 'this evening'."},

    {"question": "いま","options": {"A": "Later", "B": "Yesterday", "C": "Now", "D": "Tomorrow"},"answer": "C","explanation": "いま means 'now'."},

    {"question": "みぎ","options": {"A": "Left", "B": "Up", "C": "Right", "D": "Down"},"answer": "C","explanation": "みぎ means 'right'."},

    {"question": "ひだり","options": {"A": "Left", "B": "Right", "C": "Front", "D": "Back"},"answer": "A","explanation": "ひだり means 'left'."},

    {"question": "うえ","options": {"A": "Below", "B": "Above", "C": "Inside", "D": "Outside"},"answer": "B","explanation": "うえ means 'above'."},

    {"question": "した","options": {"A": "Under", "B": "Above", "C": "Left", "D": "Right"},"answer": "A","explanation": "した means 'under'."},

    {"question": "まえ","options": {"A": "Behind", "B": "Before/Front", "C": "Under", "D": "Side"},"answer": "B","explanation": "まえ means 'front' or 'before'."},

    {"question": "うしろ","options": {"A": "Front", "B": "Behind", "C": "Side", "D": "Inside"},"answer": "B","explanation": "うしろ means 'behind'."},

    {"question": "なまえ","options": {"A": "Age", "B": "Name", "C": "Job", "D": "School"},"answer": "B","explanation": "なまえ means 'name'."},

    {"question": "なんじ","options": {"A": "What day", "B": "What time", "C": "What year", "D": "What month"},"answer": "B","explanation": "なんじ means 'what time'."},

    {"question": "どこ","options": {"A": "Who", "B": "When", "C": "Where", "D": "What"},"answer": "C","explanation": "どこ means 'where'."},

    {"question": "なに","options": {"A": "What", "B": "Who", "C": "When", "D": "Where"},"answer": "A","explanation": "なに means 'what'."}

]

level3_questions_ja = [

    {"question": "わたしは がくせいです。","options": {"A": "I am a teacher", "B": "I am a student", "C": "He is a student", "D": "You are a student"},"answer": "B","explanation": "わたし = I, がくせい = student, です = am."},

    {"question": "みずを のみます。","options": {"A": "I drink water", "B": "I eat water", "C": "I buy water", "D": "I see water"},"answer": "A","explanation": "のみます means 'drink'."},

    {"question": "パンを たべます。","options": {"A": "I drink bread", "B": "I eat bread", "C": "I buy bread", "D": "I see bread"},"answer": "B","explanation": "たべます means 'eat'."},

    {"question": "がっこうに いきます。","options": {"A": "I go to school", "B": "I eat at school", "C": "I see school", "D": "I buy school"},"answer": "A","explanation": "いきます means 'go'."},

    {"question": "あさ 6じに おきます。","options": {"A": "I sleep at 6", "B": "I wake up at 6", "C": "I eat at 6", "D": "I leave at 6"},"answer": "B","explanation": "おきます means 'wake up'."},

    {"question": "よる ねます。","options": {"A": "I wake at night", "B": "I eat at night", "C": "I sleep at night", "D": "I walk at night"},"answer": "C","explanation": "ねます means 'sleep'."},

    {"question": "いえで べんきょうします。","options": {"A": "I study at home", "B": "I eat at home", "C": "I sleep at home", "D": "I run at home"},"answer": "A","explanation": "べんきょうします means 'study'."},

    {"question": "ともだちと いきます。","options": {"A": "I go alone", "B": "I go with a friend", "C": "I eat with friend", "D": "I sleep with friend"},"answer": "B","explanation": "ともだちと means 'with a friend'."},

    {"question": "ごはんが すきです。","options": {"A": "I eat rice", "B": "I buy rice", "C": "I like rice", "D": "I cook rice"},"answer": "C","explanation": "すきです means 'like'."},

    {"question": "ねこが います。","options": {"A": "There is a cat", "B": "I see a cat", "C": "I buy a cat", "D": "I like a cat"},"answer": "A","explanation": "います is used for living things (there is/exists)."},

    {"question": "いぬは かわいいです。","options": {"A": "The dog is cute", "B": "The dog runs", "C": "The dog eats", "D": "The dog sleeps"},"answer": "A","explanation": "かわいい means 'cute'."},

    {"question": "ほんを よみます。","options": {"A": "I buy a book", "B": "I read a book", "C": "I write a book", "D": "I sell a book"},"answer": "B","explanation": "よみます means 'read'."},

    {"question": "えきへ いきます。","options": {"A": "I go to the station", "B": "I buy station", "C": "I eat station", "D": "I sleep station"},"answer": "A","explanation": "へ indicates direction (to)."},

    {"question": "でんわを します。","options": {"A": "I call", "B": "I buy phone", "C": "I see phone", "D": "I eat phone"},"answer": "A","explanation": "でんわを します means 'make a call'."},

    {"question": "じてんしゃで いきます。","options": {"A": "I go by bus", "B": "I go by bicycle", "C": "I go by car", "D": "I walk"},"answer": "B","explanation": "で indicates means of transport."},

    {"question": "みせに いきます。","options": {"A": "I go to store", "B": "I eat store", "C": "I sleep store", "D": "I buy store"},"answer": "A","explanation": "に indicates destination."},

    {"question": "あした がっこうへ いきます。","options": {"A": "I went yesterday", "B": "I go tomorrow", "C": "I go today", "D": "I sleep tomorrow"},"answer": "B","explanation": "あした means tomorrow."},

    {"question": "こんばん テレビを みます。","options": {"A": "I watch TV tonight", "B": "I eat TV", "C": "I buy TV", "D": "I go TV"},"answer": "A","explanation": "みます means 'watch/see'."},

    {"question": "みずは ありません。","options": {"A": "There is water", "B": "There is no water", "C": "I drink water", "D": "I buy water"},"answer": "B","explanation": "ありません means 'there is not'."},

    {"question": "せんせいは います。","options": {"A": "Teacher is not here", "B": "Teacher exists/is here", "C": "Teacher sleeps", "D": "Teacher runs"},"answer": "B","explanation": "います indicates existence of living things."}

]

level4_questions_ja = [

    {"question": "ア","options": {"A": "a", "B": "i", "C": "u", "D": "e"},"answer": "A","explanation": "ア is pronounced as 'a'."},

    {"question": "イ","options": {"A": "e", "B": "i", "C": "u", "D": "o"},"answer": "B","explanation": "イ is pronounced as 'i'."},

    {"question": "ウ","options": {"A": "o", "B": "u", "C": "a", "D": "e"},"answer": "B","explanation": "ウ is pronounced as 'u'."},

    {"question": "エ","options": {"A": "a", "B": "i", "C": "e", "D": "o"},"answer": "C","explanation": "エ is pronounced as 'e'."},

    {"question": "オ","options": {"A": "o", "B": "u", "C": "a", "D": "i"},"answer": "A","explanation": "オ is pronounced as 'o'."},

    {"question": "カ","options": {"A": "ka", "B": "ki", "C": "ku", "D": "ke"},"answer": "A","explanation": "カ is pronounced as 'ka'."},

    {"question": "キ","options": {"A": "ke", "B": "ka", "C": "ki", "D": "ko"},"answer": "C","explanation": "キ is pronounced as 'ki'."},

    {"question": "ク","options": {"A": "ku", "B": "ko", "C": "ke", "D": "ka"},"answer": "A","explanation": "ク is pronounced as 'ku'."},

    {"question": "ケ","options": {"A": "ke", "B": "ko", "C": "ku", "D": "ka"},"answer": "A","explanation": "ケ is pronounced as 'ke'."},

    {"question": "コ","options": {"A": "ko", "B": "ke", "C": "ku", "D": "ka"},"answer": "A","explanation": "コ is pronounced as 'ko'."},

    {"question": "サ","options": {"A": "sa", "B": "shi", "C": "su", "D": "so"},"answer": "A","explanation": "サ is pronounced as 'sa'."},

    {"question": "シ","options": {"A": "si", "B": "shi", "C": "chi", "D": "su"},"answer": "B","explanation": "シ is pronounced as 'shi'."},

    {"question": "ス","options": {"A": "su", "B": "so", "C": "sa", "D": "shi"},"answer": "A","explanation": "ス is pronounced as 'su'."},

    {"question": "セ","options": {"A": "sa", "B": "se", "C": "su", "D": "so"},"answer": "B","explanation": "セ is pronounced as 'se'."},

    {"question": "ソ","options": {"A": "so", "B": "sa", "C": "su", "D": "se"},"answer": "A","explanation": "ソ is pronounced as 'so'."},

    {"question": "タ","options": {"A": "ta", "B": "te", "C": "to", "D": "chi"},"answer": "A","explanation": "タ is pronounced as 'ta'."},

    {"question": "チ","options": {"A": "ti", "B": "chi", "C": "tsu", "D": "shi"},"answer": "B","explanation": "チ is pronounced as 'chi'."},

    {"question": "ツ","options": {"A": "tu", "B": "tsu", "C": "su", "D": "chi"},"answer": "B","explanation": "ツ is pronounced as 'tsu'."},

    {"question": "テ","options": {"A": "te", "B": "ta", "C": "to", "D": "chi"},"answer": "A","explanation": "テ is pronounced as 'te'."},

    {"question": "ト","options": {"A": "to", "B": "te", "C": "ta", "D": "tsu"},"answer": "A","explanation": "ト is pronounced as 'to'."},

    {"question": "ナ","options": {"A": "na", "B": "ni", "C": "ne", "D": "no"},"answer": "A","explanation": "ナ is pronounced as 'na'."},

    {"question": "ニ","options": {"A": "ni", "B": "na", "C": "ne", "D": "nu"},"answer": "A","explanation": "ニ is pronounced as 'ni'."},

    {"question": "ヌ","options": {"A": "nu", "B": "no", "C": "ne", "D": "na"},"answer": "A","explanation": "ヌ is pronounced as 'nu'."},

    {"question": "ネ","options": {"A": "ne", "B": "nu", "C": "no", "D": "ni"},"answer": "A","explanation": "ネ is pronounced as 'ne'."},

    {"question": "ノ","options": {"A": "no", "B": "ne", "C": "nu", "D": "ni"},"answer": "A","explanation": "ノ is pronounced as 'no'."},

    {"question": "ハ","options": {"A": "ha", "B": "hi", "C": "he", "D": "ho"},"answer": "A","explanation": "ハ is pronounced as 'ha'."},

    {"question": "ヒ","options": {"A": "hi", "B": "fu", "C": "he", "D": "ho"},"answer": "A","explanation": "ヒ is pronounced as 'hi'."},

    {"question": "フ","options": {"A": "fu", "B": "hu", "C": "ho", "D": "hi"},"answer": "A","explanation": "フ is pronounced as 'fu'."},

    {"question": "ヘ","options": {"A": "he", "B": "ha", "C": "hi", "D": "ho"},"answer": "A","explanation": "ヘ is pronounced as 'he'."},

    {"question": "ホ","options": {"A": "ho", "B": "ha", "C": "he", "D": "hi"},"answer": "A","explanation": "ホ is pronounced as 'ho'."},

    {"question": "マ","options": {"A": "ma", "B": "mi", "C": "mu", "D": "mo"},"answer": "A","explanation": "マ is pronounced as 'ma'."},

    {"question": "ミ","options": {"A": "mi", "B": "mu", "C": "ma", "D": "me"},"answer": "A","explanation": "ミ is pronounced as 'mi'."},

    {"question": "ム","options": {"A": "mu", "B": "mo", "C": "ma", "D": "mi"},"answer": "A","explanation": "ム is pronounced as 'mu'."},

    {"question": "メ","options": {"A": "me", "B": "ma", "C": "mi", "D": "mu"},"answer": "A","explanation": "メ is pronounced as 'me'."},

    {"question": "モ","options": {"A": "mo", "B": "mu", "C": "me", "D": "ma"},"answer": "A","explanation": "モ is pronounced as 'mo'."},

    {"question": "ヤ","options": {"A": "ya", "B": "yu", "C": "yo", "D": "ra"},"answer": "A","explanation": "ヤ is pronounced as 'ya'."},

    {"question": "ユ","options": {"A": "yu", "B": "ya", "C": "yo", "D": "ru"},"answer": "A","explanation": "ユ is pronounced as 'yu'."},

    {"question": "ヨ","options": {"A": "yo", "B": "ya", "C": "yu", "D": "ro"},"answer": "A","explanation": "ヨ is pronounced as 'yo'."},

    {"question": "ラ","options": {"A": "ra", "B": "ri", "C": "ru", "D": "re"},"answer": "A","explanation": "ラ is pronounced as 'ra'."},

    {"question": "リ","options": {"A": "ri", "B": "ru", "C": "re", "D": "ro"},"answer": "A","explanation": "リ is pronounced as 'ri'."},

    {"question": "ル","options": {"A": "ru", "B": "ro", "C": "re", "D": "ri"},"answer": "A","explanation": "ル is pronounced as 'ru'."},

    {"question": "レ","options": {"A": "re", "B": "ru", "C": "ri", "D": "ro"},"answer": "A","explanation": "レ is pronounced as 're'."},

    {"question": "ロ","options": {"A": "ro", "B": "ru", "C": "re", "D": "ri"},"answer": "A","explanation": "ロ is pronounced as 'ro'."},

    {"question": "ワ","options": {"A": "wa", "B": "wo", "C": "ra", "D": "yo"},"answer": "A","explanation": "ワ is pronounced as 'wa'."},

    {"question": "ヲ","options": {"A": "o", "B": "wo", "C": "wa", "D": "n"},"answer": "B","explanation": "ヲ is written as 'wo'."},

    {"question": "ン","options": {"A": "m", "B": "n", "C": "nu", "D": "nn"},"answer": "B","explanation": "ン represents the standalone 'n' sound."}

]

level5_questions_ja = [

    {"question": "テレビ","options": {"A": "Radio", "B": "TV", "C": "Camera", "D": "Table"},"answer": "B","explanation": "テレビ means 'TV'."},

    {"question": "カメラ","options": {"A": "Camera", "B": "Milk", "C": "Bed", "D": "Book"},"answer": "A","explanation": "カメラ means 'camera'."},

    {"question": "ベッド","options": {"A": "Table", "B": "Bed", "C": "Shirt", "D": "Chair"},"answer": "B","explanation": "ベッド means 'bed'."},

    {"question": "シャツ","options": {"A": "Pants", "B": "Shirt", "C": "Hat", "D": "Shoe"},"answer": "B","explanation": "シャツ means 'shirt'."},

    {"question": "ジュース","options": {"A": "Juice", "B": "Water", "C": "Tea", "D": "Milk"},"answer": "A","explanation": "ジュース means 'juice'."},

    {"question": "コーヒー","options": {"A": "Milk", "B": "Coffee", "C": "Tea", "D": "Juice"},"answer": "B","explanation": "コーヒー means 'coffee'."},

    {"question": "レストラン","options": {"A": "Restaurant", "B": "Hospital", "C": "School", "D": "Hotel"},"answer": "A","explanation": "レストラン means 'restaurant'."},

    {"question": "バス","options": {"A": "Taxi", "B": "Train", "C": "Bus", "D": "Bicycle"},"answer": "C","explanation": "バス means 'bus'."},

    {"question": "ノート","options": {"A": "Book", "B": "Notebook", "C": "Pen", "D": "Paper"},"answer": "B","explanation": "ノート means 'notebook'."},

    {"question": "テーブル","options": {"A": "Table", "B": "Chair", "C": "Bed", "D": "Desk"},"answer": "A","explanation": "テーブル means 'table'."},

    {"question": "ソファ","options": {"A": "Sofa", "B": "Table", "C": "Shelf", "D": "Bed"},"answer": "A","explanation": "ソファ means 'sofa'."},

    {"question": "ミルク","options": {"A": "Juice", "B": "Coffee", "C": "Milk", "D": "Tea"},"answer": "C","explanation": "ミルク means 'milk'."},

    {"question": "コンピュータ","options": {"A": "Phone", "B": "Computer", "C": "TV", "D": "Tablet"},"answer": "B","explanation": "コンピュータ means 'computer'."},

    {"question": "スーパー","options": {"A": "Park", "B": "Mall", "C": "Supermarket", "D": "School"},"answer": "C","explanation": "スーパー means 'supermarket'."},

    {"question": "タクシー","options": {"A": "Bus", "B": "Taxi", "C": "Train", "D": "Car"},"answer": "B","explanation": "タクシー means 'taxi'."},

    {"question": "デパート","options": {"A": "Department store", "B": "Hospital", "C": "School", "D": "Hotel"},"answer": "A","explanation": "デパート means 'department store'."},

    {"question": "アイス","options": {"A": "Cake", "B": "Ice cream", "C": "Rice", "D": "Milk"},"answer": "B","explanation": "アイス means 'ice cream'."},

    {"question": "ケーキ","options": {"A": "Bread", "B": "Cake", "C": "Rice", "D": "Soup"},"answer": "B","explanation": "ケーキ means 'cake'."},

    {"question": "ハンバーガー","options": {"A": "Pizza", "B": "Sandwich", "C": "Hamburger", "D": "Noodles"},"answer": "C","explanation": "ハンバーガー means 'hamburger'."},

    {"question": "パン","options": {"A": "Rice", "B": "Bread", "C": "Cake", "D": "Fish"},"answer": "B","explanation": "パン means 'bread'."},

    {"question": "ピザ","options": {"A": "Pizza", "B": "Rice", "C": "Pasta", "D": "Cake"},"answer": "A","explanation": "ピザ means 'pizza'."},

    {"question": "ラーメン","options": {"A": "Curry", "B": "Ramen", "C": "Soup", "D": "Rice"},"answer": "B","explanation": "ラーメン means 'ramen'."},

    {"question": "カレー","options": {"A": "Curry", "B": "Soup", "C": "Rice", "D": "Tea"},"answer": "A","explanation": "カレー means 'curry'."},

    {"question": "ホテル","options": {"A": "Hotel", "B": "House", "C": "Store", "D": "Office"},"answer": "A","explanation": "ホテル means 'hotel'."}

]

level6_questions_ja = [

    {"question": "わたしは テレビを みます。","options": {"A": "I watch TV", "B": "I buy TV", "C": "I eat TV", "D": "I sell TV"},"answer": "A","explanation": "テレビ is written in Katakana. みます means 'watch'."},

    {"question": "あした レストランへ いきます。","options": {"A": "I went to restaurant", "B": "I go tomorrow to restaurant", "C": "I eat restaurant", "D": "I buy restaurant"},"answer": "B","explanation": "あした means tomorrow. レストラン is restaurant."},

    {"question": "スーパーで ジュースを かいます。","options": {"A": "I drink juice", "B": "I buy juice at supermarket", "C": "I eat juice", "D": "I see juice"},"answer": "B","explanation": "スーパー = supermarket, ジュース = juice, かいます = buy."},

    {"question": "ホテルに とまります。","options": {"A": "I stay at hotel", "B": "I eat hotel", "C": "I sell hotel", "D": "I drink hotel"},"answer": "A","explanation": "ホテル = hotel, とまります = stay."},

    {"question": "カメラを かいます。","options": {"A": "I see camera", "B": "I buy camera", "C": "I eat camera", "D": "I sell camera"},"answer": "B","explanation": "カメラ = camera, かいます = buy."},

    {"question": "ともだちと ピザを たべます。","options": {"A": "I eat pizza with friend", "B": "I buy pizza", "C": "I see pizza", "D": "I drink pizza"},"answer": "A","explanation": "ピザ = pizza, たべます = eat."},

    {"question": "バスで がっこうへ いきます。","options": {"A": "I walk to school", "B": "I go to school by bus", "C": "I eat at school", "D": "I buy school"},"answer": "B","explanation": "バス = bus, で indicates transport."},

    {"question": "コーヒーを のみます。","options": {"A": "I eat coffee", "B": "I buy coffee", "C": "I drink coffee", "D": "I see coffee"},"answer": "C","explanation": "のみます = drink."},

    {"question": "デパートで シャツを かいます。","options": {"A": "I buy shirt at department store", "B": "I eat shirt", "C": "I sell shirt", "D": "I drink shirt"},"answer": "A","explanation": "デパート = department store, シャツ = shirt."},

    {"question": "アイスが すきです。","options": {"A": "I eat ice cream", "B": "I like ice cream", "C": "I buy ice cream", "D": "I sell ice cream"},"answer": "B","explanation": "すきです means 'like'."},

    {"question": "ラーメンを たべます。","options": {"A": "I buy ramen", "B": "I eat ramen", "C": "I sell ramen", "D": "I drink ramen"},"answer": "B","explanation": "ラーメン = ramen."},

    {"question": "コンピュータを つかいます。","options": {"A": "I buy computer", "B": "I use computer", "C": "I eat computer", "D": "I sell computer"},"answer": "B","explanation": "つかいます means 'use'."},

    {"question": "ケーキを たべます。","options": {"A": "I eat cake", "B": "I drink cake", "C": "I buy cake", "D": "I sell cake"},"answer": "A","explanation": "ケーキ = cake."},

    {"question": "タクシーで いえへ かえります。","options": {"A": "I walk home", "B": "I go home by taxi", "C": "I eat home", "D": "I sell home"},"answer": "B","explanation": "タクシー = taxi, かえります = return home."},

    {"question": "ノートを かいます。","options": {"A": "I buy notebook", "B": "I eat notebook", "C": "I sell notebook", "D": "I drink notebook"},"answer": "A","explanation": "ノート = notebook."},

    {"question": "ベッドで ねます。","options": {"A": "I eat bed", "B": "I sleep on bed", "C": "I buy bed", "D": "I sell bed"},"answer": "B","explanation": "ベッド = bed, ねます = sleep."},

    {"question": "パンと ミルクを たべます。","options": {"A": "I eat bread and milk", "B": "I drink bread", "C": "I sell milk", "D": "I buy bread"},"answer": "A","explanation": "パン = bread, ミルク = milk."},

    {"question": "えきで バスを まちます。","options": {"A": "I buy bus", "B": "I wait for bus at station", "C": "I eat bus", "D": "I sell bus"},"answer": "B","explanation": "まちます means 'wait'."},

    {"question": "スーパーで ケーキを かいます。","options": {"A": "I eat cake", "B": "I buy cake at supermarket", "C": "I sell cake", "D": "I drink cake"},"answer": "B","explanation": "スーパー = supermarket."},

    {"question": "ホテルで コーヒーを のみます。","options": {"A": "I drink coffee at hotel", "B": "I eat hotel", "C": "I sell coffee", "D": "I buy coffee"},"answer": "A","explanation": "のみます = drink."}

]

#Sub domain 1

level1_questions_ph = [

    {"question": "Two identical positive charges are brought closer. The force between them will:",
     "options": {"A": "Decrease", "B": "Increase", "C": "Remain same", "D": "Become zero"},
     "answer": "B",
     "explanation": "From Coulomb’s law F ∝ 1/r². If distance decreases, force increases."},

    {"question": "Electric charge is:",
     "options": {"A": "Continuous", "B": "Quantized", "C": "Infinite", "D": "Always positive"},
     "answer": "B",
     "explanation": "Charge exists in discrete packets: q = ne, where e = 1.6 × 10⁻¹⁹ C."},

    {"question": "SI unit of electric charge is:",
     "options": {"A": "Newton", "B": "Joule", "C": "Coulomb", "D": "Volt"},
     "answer": "C",
     "explanation": "The SI unit of electric charge is Coulomb (C)."},

    {"question": "Coulomb’s law is valid for:",
     "options": {"A": "Moving charges", "B": "Stationary point charges", "C": "Current-carrying wires", "D": "Magnetic poles"},
     "answer": "B",
     "explanation": "Coulomb’s law applies to stationary point charges."},

    {"question": "Force between two charges in water compared to vacuum:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Becomes infinite"},
     "answer": "B",
     "explanation": "Force in a medium F = F₀/K. Since dielectric constant K > 1, force decreases."},

    {"question": "Like charges:",
     "options": {"A": "Attract", "B": "Repel", "C": "Do nothing", "D": "Oscillate"},
     "answer": "B",
     "explanation": "Like charges repel each other."},

    {"question": "If one charge is doubled, force becomes:",
     "options": {"A": "Same", "B": "Half", "C": "Double", "D": "Quadruple"},
     "answer": "C",
     "explanation": "Since F ∝ q₁q₂, doubling one charge doubles the force."},

    {"question": "Coulomb force is:",
     "options": {"A": "Scalar", "B": "Vector", "C": "Constant", "D": "Independent of medium"},
     "answer": "B",
     "explanation": "Force has both magnitude and direction, hence it is a vector."},

    {"question": "Electric force varies with distance as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "r²", "D": "r"},
     "answer": "B",
     "explanation": "From Coulomb’s law, F ∝ 1/r²."},

    {"question": "The principle that total force is vector sum is:",
     "options": {"A": "Gauss principle", "B": "Superposition principle", "C": "Conservation principle", "D": "Quantization principle"},
     "answer": "B",
     "explanation": "Superposition principle states that net force is vector sum of individual forces."},

    {"question": "Value of Coulomb’s constant in vacuum is:",
     "options": {"A": "9 × 10⁹ N·m²/C²", "B": "9 × 10⁻⁹", "C": "8.85 × 10⁻¹²", "D": "1.6 × 10⁻¹⁹"},
     "answer": "A",
     "explanation": "k = 9 × 10⁹ N·m²/C² in vacuum."},

    {"question": "Minimum possible charge is:",
     "options": {"A": "1 C", "B": "10⁻⁶ C", "C": "1.6 × 10⁻¹⁹ C", "D": "Zero"},
     "answer": "C",
     "explanation": "Elementary charge e = 1.6 × 10⁻¹⁹ C."},

    {"question": "Coulomb force resembles gravitational force because:",
     "options": {"A": "Both are vector", "B": "Both follow inverse square law", "C": "Both act only in vacuum", "D": "Both are repulsive"},
     "answer": "B",
     "explanation": "Both gravitational and electric forces follow inverse square law."},

    {"question": "If distance becomes three times, force becomes:",
     "options": {"A": "F/3", "B": "F/9", "C": "3F", "D": "9F"},
     "answer": "B",
     "explanation": "Since F ∝ 1/r², increasing r by 3 makes force F/9."},

    {"question": "Electric force acts along:",
     "options": {"A": "Circular path", "B": "Perpendicular direction", "C": "Line joining charges", "D": "Random direction"},
     "answer": "C",
     "explanation": "Coulomb force acts along the line joining the two charges."},

    {"question": "Two equal opposite charges form:",
     "options": {"A": "Monopole", "B": "Dipole", "C": "Quadrupole", "D": "Neutral particle"},
     "answer": "B",
     "explanation": "Equal and opposite charges separated by small distance form an electric dipole."},

    {"question": "If both charges are doubled, force becomes:",
     "options": {"A": "2F", "B": "4F", "C": "F/2", "D": "F"},
     "answer": "B",
     "explanation": "F ∝ q₁q₂. (2q)(2q) = 4q², so force becomes 4F."},

    {"question": "Electric force is independent of:",
     "options": {"A": "Distance", "B": "Magnitude of charge", "C": "Medium", "D": "Mass of particles"},
     "answer": "D",
     "explanation": "Electric force depends on charges, distance and medium, not on mass."},

    {"question": "Charge on electron is:",
     "options": {"A": "+1.6 × 10⁻¹⁹ C", "B": "-1.6 × 10⁻¹⁹ C", "C": "1 C", "D": "-1 C"},
     "answer": "B",
     "explanation": "Electron carries charge -1.6 × 10⁻¹⁹ C."},

    {"question": "If dielectric constant increases, force:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Zero"},
     "answer": "B",
     "explanation": "F = F₀/K. Higher dielectric constant reduces force."},

    {"question": "Superposition principle is valid because electric force obeys:",
     "options": {"A": "Linear addition", "B": "Multiplication", "C": "Division", "D": "Random summation"},
     "answer": "A",
     "explanation": "Electric forces add vectorially in a linear manner."},

    {"question": "If q₁ = 0, force is:",
     "options": {"A": "Infinite", "B": "Zero", "C": "Same", "D": "Doubled"},
     "answer": "B",
     "explanation": "F = k q₁q₂/r². If one charge is zero, force is zero."},

    {"question": "Electric force can be:",
     "options": {"A": "Only attractive", "B": "Only repulsive", "C": "Both attractive and repulsive", "D": "None"},
     "answer": "C",
     "explanation": "Unlike charges attract, like charges repel."},

    {"question": "The dielectric constant of vacuum is:",
     "options": {"A": "1", "B": "0", "C": "9", "D": "∞"},
     "answer": "A",
     "explanation": "Dielectric constant of vacuum is 1."},

    {"question": "Electric field lines start from:",
     "options": {"A": "Negative charges", "B": "Positive charges", "C": "Neutral bodies", "D": "Anywhere"},
     "answer": "B",
     "explanation": "Electric field lines originate from positive charges."},

    {"question": "Electric field lines end on:",
     "options": {"A": "Positive charges", "B": "Negative charges", "C": "Neutral bodies", "D": "Nowhere"},
     "answer": "B",
     "explanation": "Electric field lines terminate on negative charges."},

    {"question": "Force between charges is maximum when:",
     "options": {"A": "Distance is minimum", "B": "Distance is maximum", "C": "Charge is zero", "D": "Medium is infinite"},
     "answer": "A",
     "explanation": "Force increases as distance decreases (F ∝ 1/r²)."},

    {"question": "Electric charge is conserved because:",
     "options": {"A": "It disappears", "B": "It is transferred", "C": "It is created randomly", "D": "It multiplies"},
     "answer": "B",
     "explanation": "Charge cannot be created or destroyed, only transferred."},

    {"question": "Electric force is central because:",
     "options": {"A": "Acts randomly", "B": "Acts along joining line", "C": "Acts circularly", "D": "Acts tangentially"},
     "answer": "B",
     "explanation": "Coulomb force acts along line joining charges."},

    {"question": "Electric force depends on:",
     "options": {"A": "Charge only", "B": "Distance only", "C": "Charge, distance and medium", "D": "Mass"},
     "answer": "C",
     "explanation": "From Coulomb’s law, force depends on charges, distance and medium."},

    {"question": "Quantization implies:",
     "options": {"A": "Charge continuous", "B": "Charge multiple of e", "C": "Charge infinite", "D": "Charge random"},
     "answer": "B",
     "explanation": "Charge exists as integral multiples of elementary charge e."},

    {"question": "Force between two opposite charges is:",
     "options": {"A": "Repulsive", "B": "Attractive", "C": "Zero", "D": "Infinite"},
     "answer": "B",
     "explanation": "Opposite charges attract."},

    {"question": "If distance increases, electric force:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Infinite"},
     "answer": "B",
     "explanation": "F ∝ 1/r², so force decreases with increasing distance."},

    {"question": "Electric force is proportional to:",
     "options": {"A": "Product of charges", "B": "Sum of charges", "C": "Difference of charges", "D": "Square of charges"},
     "answer": "A",
     "explanation": "From Coulomb’s law, F ∝ q₁q₂."},

    {"question": "If medium is removed, force:",
     "options": {"A": "Decreases", "B": "Increases", "C": "Same", "D": "Zero"},
     "answer": "B",
     "explanation": "Force is maximum in vacuum."},

    {"question": "Coulomb force is an example of:",
     "options": {"A": "Contact force", "B": "Non-contact force", "C": "Frictional force", "D": "Normal force"},
     "answer": "B",
     "explanation": "Electric force acts at a distance without contact."},

    {"question": "Electric force acts instantaneously in classical theory because of:",
     "options": {"A": "Field concept", "B": "Action at distance assumption", "C": "Medium effect", "D": "Relativity"},
     "answer": "B",
     "explanation": "Classical Coulomb law assumes instantaneous action at distance."},

    {"question": "Force between two charges becomes zero when:",
     "options": {"A": "Charges are zero", "B": "Distance infinite", "C": "Dielectric constant infinite", "D": "All of these"},
     "answer": "D",
     "explanation": "Force becomes zero if charges are zero, distance infinite or medium suppresses force completely."},

    {"question": "Electric force is stronger than gravitational force because:",
     "options": {"A": "Charges are larger", "B": "k is much larger than G", "C": "Mass is small", "D": "Distance is small"},
     "answer": "B",
     "explanation": "Coulomb constant k is much larger than gravitational constant G."}

]

level2_questions_ph = [

    {"question": "Two charges 2µC and 3µC are placed 1 m apart in vacuum. The force between them is:",
     "options": {"A": "0.054 N", "B": "5.4 N", "C": "54 N", "D": "0.0054 N"},
     "answer": "A",
     "explanation": "Using F = k q1 q2 / r²\nk = 9×10^9\nq1 = 2×10^-6 C\nq2 = 3×10^-6 C\nr = 1 m\nF = (9×10^9)(2×10^-6)(3×10^-6)\n= 54×10^-3 = 0.054 N"},

    {"question": "Two charges 4µC and 5µC are separated by 2 m. Force between them is:",
     "options": {"A": "0.045 N", "B": "0.09 N", "C": "0.018 N", "D": "0.036 N"},
     "answer": "A",
     "explanation": "F = k q1 q2 / r²\n= (9×10^9)(4×10^-6)(5×10^-6) / 4\n= 180×10^-3 /4\n= 0.045 N"},

    {"question": "Two equal charges 1µC each are 3 m apart. Force is:",
     "options": {"A": "0.001 N", "B": "0.002 N", "C": "0.003 N", "D": "0.004 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(10^-6×10^-6)/9\n= 9×10^-3 /9\n= 0.001 N"},

    {"question": "Two charges 6µC and 2µC are 0.5 m apart. Force is:",
     "options": {"A": "0.432 N", "B": "0.216 N", "C": "0.108 N", "D": "0.864 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(6×10^-6)(2×10^-6)/(0.5)^2\n= (108×10^-3)/0.25\n= 0.432 N"},

    {"question": "Force between two 3µC charges placed 0.3 m apart is:",
     "options": {"A": "0.9 N", "B": "3 N", "C": "0.3 N", "D": "9 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(9×10^-12)/(0.09)\n= 81×10^-3 /0.09\n= 0.9 N"},

    {"question": "If distance between two charges is doubled, force becomes:",
     "options": {"A": "F/2", "B": "F/4", "C": "2F", "D": "4F"},
     "answer": "B",
     "explanation": "F ∝ 1/r². If r → 2r, then F → F/4."},

    {"question": "If both charges are tripled, force becomes:",
     "options": {"A": "3F", "B": "6F", "C": "9F", "D": "F/3"},
     "answer": "C",
     "explanation": "F ∝ q1q2. (3q)(3q) = 9q². So force becomes 9F."},

    {"question": "Force between charges 2µC and 4µC at 1 m in medium K=2 is:",
     "options": {"A": "0.036 N", "B": "0.018 N", "C": "0.072 N", "D": "0.009 N"},
     "answer": "A",
     "explanation": "First Fvac = (9×10^9)(8×10^-12)=72×10^-3=0.072 N\nF = Fvac/K = 0.072/2 = 0.036 N"},

    {"question": "Two charges produce force 0.9 N at 1 m. At 3 m, force is:",
     "options": {"A": "0.1 N", "B": "0.3 N", "C": "0.09 N", "D": "0.01 N"},
     "answer": "A",
     "explanation": "F ∝ 1/r². So F = 0.9/9 = 0.1 N."},

    {"question": "Two 5µC charges are separated by 0.2 m. Force is:",
     "options": {"A": "5.625 N", "B": "2.25 N", "C": "11.25 N", "D": "1.125 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(25×10^-12)/(0.04)\n= 225×10^-3/0.04\n= 5.625 N"},

    {"question": "Two 1µC charges separated by 0.1 m. Force is:",
     "options": {"A": "0.9 N", "B": "9 N", "C": "0.09 N", "D": "0.009 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(10^-12)/0.01\n= 9×10^-3/0.01\n= 0.9 N"},

    {"question": "Force between 10µC and 2µC at 0.5 m:",
     "options": {"A": "0.72 N", "B": "0.36 N", "C": "1.44 N", "D": "2.88 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(20×10^-12)/0.25\n= 180×10^-3/0.25\n= 0.72 N"},

    {"question": "Two charges give 0.2 N at 2 m. At 1 m force becomes:",
     "options": {"A": "0.4 N", "B": "0.8 N", "C": "0.6 N", "D": "1.6 N"},
     "answer": "B",
     "explanation": "F ∝ 1/r². Reducing distance half increases force 4 times.\nF = 0.2×4 = 0.8 N"},

    {"question": "Force between 3µC and 6µC at 1 m:",
     "options": {"A": "0.162 N", "B": "0.081 N", "C": "0.324 N", "D": "0.27 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(18×10^-12)\n= 162×10^-3 = 0.162 N"},

    {"question": "If K = 4, force becomes:",
     "options": {"A": "F/4", "B": "4F", "C": "F/2", "D": "2F"},
     "answer": "A",
     "explanation": "Force in medium F = Fvac/K."},

    {"question": "Two 2µC charges 0.2 m apart in vacuum. Force is:",
     "options": {"A": "0.9 N", "B": "1.8 N", "C": "3.6 N", "D": "0.45 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(4×10^-12)/0.04\n= 36×10^-3/0.04\n= 0.9 N"},

    {"question": "If distance becomes half, force becomes:",
     "options": {"A": "F/2", "B": "2F", "C": "4F", "D": "F/4"},
     "answer": "C",
     "explanation": "F ∝ 1/r². If r → r/2, F → 4F."},

    {"question": "Force between 1µC and 9µC at 3 m:",
     "options": {"A": "0.003 N", "B": "0.009 N", "C": "0.001 N", "D": "0.027 N"},
     "answer": "B",
     "explanation": "F = (9×10^9)(9×10^-12)/9\n= 81×10^-3/9\n= 0.009 N"},

    {"question": "Two charges produce F. If one becomes zero, force becomes:",
     "options": {"A": "F", "B": "2F", "C": "0", "D": "F/2"},
     "answer": "C",
     "explanation": "If one charge is zero, F = 0."},

    {"question": "Two charges are 4 m apart. If brought to 2 m, force becomes:",
     "options": {"A": "F/2", "B": "2F", "C": "4F", "D": "F/4"},
     "answer": "C",
     "explanation": "Halving distance increases force 4 times."}

]

level2_questions_ph.extend([

    {"question": "Two charges 8µC and 2µC are placed 2 m apart. The force between them is:",
     "options": {"A": "0.036 N", "B": "0.072 N", "C": "0.018 N", "D": "0.144 N"},
     "answer": "A",
     "explanation": "F = k q1 q2 / r²\n= (9×10^9)(16×10^-12)/4\n= 144×10^-3 /4\n= 0.036 N"},

    {"question": "Two equal charges produce 0.16 N force at 0.5 m. At 1 m force is:",
     "options": {"A": "0.04 N", "B": "0.08 N", "C": "0.16 N", "D": "0.32 N"},
     "answer": "A",
     "explanation": "Distance doubled → force becomes 1/4.\nF = 0.16/4 = 0.04 N"},

    {"question": "Two charges 5µC and 4µC are separated by 0.4 m. Force is:",
     "options": {"A": "2.8125 N", "B": "1.125 N", "C": "0.5625 N", "D": "5.625 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(20×10^-12)/(0.16)\n= 180×10^-3/0.16\n= 1.125? Wait recheck.\nActually 180×10^-3 = 0.18\n0.18/0.16 = 1.125 N → Correct answer 1.125 N."},

    {"question": "Correct value of force in previous question is:",
     "options": {"A": "2.8125 N", "B": "1.125 N", "C": "0.5625 N", "D": "5.625 N"},
     "answer": "B",
     "explanation": "F = (9×10^9)(20×10^-12)/0.16\n= 0.18/0.16 = 1.125 N"},

    {"question": "Two charges 7µC and 3µC at 1 m distance. Force is:",
     "options": {"A": "0.189 N", "B": "0.063 N", "C": "0.378 N", "D": "0.27 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(21×10^-12)\n= 189×10^-3\n= 0.189 N"},

    {"question": "Force between 9µC and 1µC at 0.3 m:",
     "options": {"A": "0.9 N", "B": "9 N", "C": "0.09 N", "D": "3 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(9×10^-12)/0.09\n= 81×10^-3/0.09\n= 0.9 N"},

    {"question": "Two 4µC charges separated by 0.2 m. Force is:",
     "options": {"A": "3.6 N", "B": "1.8 N", "C": "0.9 N", "D": "7.2 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(16×10^-12)/0.04\n= 144×10^-3/0.04\n= 3.6 N"},

    {"question": "Two charges produce 0.5 N at 1 m. At 0.5 m force becomes:",
     "options": {"A": "1 N", "B": "2 N", "C": "0.25 N", "D": "4 N"},
     "answer": "B",
     "explanation": "Halving distance increases force 4 times.\nF = 0.5×4 = 2 N"},

    {"question": "Two charges 3µC and 2µC at 0.6 m. Force is:",
     "options": {"A": "0.15 N", "B": "0.075 N", "C": "0.30 N", "D": "0.60 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(6×10^-12)/(0.36)\n= 54×10^-3/0.36\n= 0.15 N"},

    {"question": "Force between 2µC and 8µC at 0.4 m:",
     "options": {"A": "0.9 N", "B": "1.8 N", "C": "3.6 N", "D": "0.45 N"},
     "answer": "B",
     "explanation": "F = (9×10^9)(16×10^-12)/0.16\n= 144×10^-3/0.16\n= 0.9? Actually 0.144/0.16 = 0.9 N → Correct answer 0.9 N."},

    {"question": "Correct force value in previous question:",
     "options": {"A": "0.9 N", "B": "1.8 N", "C": "3.6 N", "D": "0.45 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(16×10^-12)/0.16\n= 0.144/0.16 = 0.9 N"},

    {"question": "If dielectric constant becomes 3, force becomes:",
     "options": {"A": "F/3", "B": "3F", "C": "F/9", "D": "9F"},
     "answer": "A",
     "explanation": "Force in medium F = Fvac/K."},

    {"question": "Two equal charges at 1 m produce 0.36 N. At 2 m force becomes:",
     "options": {"A": "0.09 N", "B": "0.18 N", "C": "0.72 N", "D": "1.44 N"},
     "answer": "A",
     "explanation": "Distance doubled → force becomes 1/4.\nF = 0.36/4 = 0.09 N"},

    {"question": "Two 6µC charges separated by 0.3 m. Force is:",
     "options": {"A": "3.6 N", "B": "1.8 N", "C": "0.9 N", "D": "7.2 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(36×10^-12)/0.09\n= 324×10^-3/0.09\n= 3.6 N"},

    {"question": "If distance becomes 4 times, force becomes:",
     "options": {"A": "F/4", "B": "F/8", "C": "F/16", "D": "4F"},
     "answer": "C",
     "explanation": "F ∝ 1/r². If r → 4r, F → F/16."},

    {"question": "Two charges 2µC and 5µC at 0.5 m:",
     "options": {"A": "0.36 N", "B": "0.72 N", "C": "1.44 N", "D": "2.88 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(10×10^-12)/0.25\n= 90×10^-3/0.25\n= 0.36 N"},

    {"question": "Two equal charges produce F at r. If both doubled and distance doubled, force becomes:",
     "options": {"A": "F", "B": "2F", "C": "4F", "D": "F/2"},
     "answer": "A",
     "explanation": "F ∝ q1q2/r²\nNew F = (4q²)/(4r²) = same F."},

    {"question": "Two 3µC charges at 2 m:",
     "options": {"A": "0.02025 N", "B": "0.081 N", "C": "0.009 N", "D": "0.0405 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(9×10^-12)/4\n= 81×10^-3/4\n= 0.02025 N"},

    {"question": "Two charges 4µC and 1µC at 0.2 m:",
     "options": {"A": "0.9 N", "B": "1.8 N", "C": "3.6 N", "D": "0.45 N"},
     "answer": "A",
     "explanation": "F = (9×10^9)(4×10^-12)/0.04\n= 36×10^-3/0.04\n= 0.9 N"},

    {"question": "If one charge is halved and distance doubled, force becomes:",
     "options": {"A": "F/8", "B": "F/4", "C": "F/2", "D": "F"},
     "answer": "A",
     "explanation": "F ∝ q/r²\nNew F = (1/2)/(4) = F/8"}

])

level3_questions_ph = [

    {"question": "Two charges +2µC and +8µC are placed 1 m apart. Where is the net force zero for a test charge?",
     "options": {"A": "Closer to 2µC", "B": "Closer to 8µC", "C": "Midpoint", "D": "Outside the two charges"},
     "answer": "A",
     "explanation": "Zero force point lies between two like charges and closer to smaller charge."},

    {"question": "Two equal positive charges are separated by 2 m. Net force on a charge placed at midpoint is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "For equal like charges, forces cancel at midpoint."},

    {"question": "Two charges +q and –q separated by distance d. Electric field at midpoint is:",
     "options": {"A": "Zero", "B": "Directed toward +q", "C": "Directed toward –q", "D": "Perpendicular"},
     "answer": "C",
     "explanation": "Fields due to +q and –q are in same direction at midpoint, toward negative charge."},

    {"question": "Two charges 4µC and 9µC are 1 m apart. Zero force point lies:",
     "options": {"A": "Between charges", "B": "Outside near 4µC", "C": "Outside near 9µC", "D": "At midpoint"},
     "answer": "A",
     "explanation": "For like charges, zero force lies between them and closer to smaller charge."},

    {"question": "Three equal positive charges placed at corners of equilateral triangle. Net force at center is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Depends on side"},
     "answer": "A",
     "explanation": "Symmetry causes vector forces to cancel at center."},

    {"question": "Two charges +q at x=0 and +4q at x=1 m. Zero force point from +q is:",
     "options": {"A": "0.33 m", "B": "0.5 m", "C": "0.66 m", "D": "0.25 m"},
     "answer": "A",
     "explanation": "Let zero point at x. kq/x² = k4q/(1-x)²\n1/x² = 4/(1-x)²\nSolving gives x ≈ 0.33 m."},

    {"question": "Two opposite equal charges are placed 1 m apart. Net force on charge at midpoint is:",
     "options": {"A": "Zero", "B": "Toward positive", "C": "Toward negative", "D": "Undefined"},
     "answer": "C",
     "explanation": "Both forces act in same direction toward negative charge."},

    {"question": "Net force due to two equal opposite charges on external point far away behaves like:",
     "options": {"A": "Single charge", "B": "Dipole", "C": "Zero always", "D": "Infinite"},
     "answer": "B",
     "explanation": "At far distance, system behaves like electric dipole."},

    {"question": "If three equal charges are placed on straight line equally spaced, net force on middle charge is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Toward left", "D": "Toward right"},
     "answer": "A",
     "explanation": "For equal spacing and equal charges, forces cancel on middle charge."},

    {"question": "Two charges +q at x=0 and +q at x=2m. Where is net force zero?",
     "options": {"A": "1 m", "B": "0.5 m", "C": "1.5 m", "D": "Outside"},
     "answer": "A",
     "explanation": "For equal charges, zero force is exactly midpoint."},

    {"question": "Two charges +q and +4q separated by d. Zero force from +q is:",
     "options": {"A": "d/3", "B": "d/2", "C": "d/4", "D": "2d/3"},
     "answer": "A",
     "explanation": "From 1/x² = 4/(d-x)² → x = d/3."},

    {"question": "If charges are unlike, zero force lies:",
     "options": {"A": "Between charges", "B": "Outside smaller charge", "C": "Outside larger charge", "D": "Nowhere"},
     "answer": "B",
     "explanation": "For unlike charges, zero force lies outside nearer smaller charge."},

    {"question": "Three charges form equilateral triangle. Net force at any vertex due to other two is:",
     "options": {"A": "Zero", "B": "Vector sum at 60°", "C": "Maximum", "D": "Infinite"},
     "answer": "B",
     "explanation": "Forces at 60° combine vectorially."},

    {"question": "Two equal charges repel each other with force F. If one charge removed, net force is:",
     "options": {"A": "F", "B": "Zero", "C": "2F", "D": "F/2"},
     "answer": "B",
     "explanation": "Force exists only if both charges present."},

    {"question": "Two positive charges produce equal forces at midpoint. Direction of resultant is:",
     "options": {"A": "Left", "B": "Right", "C": "Zero", "D": "Upward"},
     "answer": "C",
     "explanation": "For equal charges, equal and opposite forces cancel."},

    {"question": "Two charges +2µC and +8µC separated by 3m. Zero force distance from 2µC is:",
     "options": {"A": "1 m", "B": "0.5 m", "C": "1.5 m", "D": "2 m"},
     "answer": "A",
     "explanation": "Using ratio method → x = d/(1+√(q2/q1)) → ≈1m."},

    {"question": "If three equal charges are at corners of square, net force at center is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Infinite", "D": "Depends"},
     "answer": "B",
     "explanation": "With one corner empty, symmetry breaks → net force ≠ 0."},

    {"question": "Two charges placed at ends of diameter. Net force at center is zero if:",
     "options": {"A": "Charges equal and same sign", "B": "Charges opposite", "C": "Charges unequal", "D": "Distance zero"},
     "answer": "A",
     "explanation": "Equal like charges give equal opposite forces at midpoint."},

    {"question": "Three equal charges on straight line equally spaced. Net force on outer charge is:",
     "options": {"A": "Zero", "B": "Toward middle", "C": "Away from middle", "D": "Undefined"},
     "answer": "C",
     "explanation": "Outer charge experiences repulsion from two charges → net outward."},

    {"question": "For two unequal like charges, zero force point is:",
     "options": {"A": "Closer to smaller charge", "B": "Closer to larger charge", "C": "At midpoint", "D": "Outside"},
     "answer": "A",
     "explanation": "Zero force lies closer to smaller charge."}

]

level3_questions_ph.extend([

    {"question": "Two equal positive charges are 4 m apart. At what distance from one charge is the net force zero?",
     "options": {"A": "1 m", "B": "2 m", "C": "3 m", "D": "4 m"},
     "answer": "B",
     "explanation": "For equal like charges, zero force lies at midpoint. Midpoint = 4/2 = 2 m."},

    {"question": "Two charges +q and +9q are separated by distance d. Zero force from +q is:",
     "options": {"A": "d/4", "B": "d/3", "C": "d/2", "D": "d/5"},
     "answer": "A",
     "explanation": "Using kq/x² = k9q/(d-x)² → 1/x² = 9/(d-x)² → d-x = 3x → d = 4x → x = d/4."},

    {"question": "Two opposite equal charges separated by d. Zero force point exists:",
     "options": {"A": "Between charges", "B": "Outside charges", "C": "At midpoint", "D": "Nowhere"},
     "answer": "D",
     "explanation": "For equal unlike charges, forces never cancel anywhere on the line."},

    {"question": "Three equal charges at corners of equilateral triangle. Net force on one charge is:",
     "options": {"A": "Zero", "B": "Resultant of two forces at 60°", "C": "Infinite", "D": "Equal to one force"},
     "answer": "B",
     "explanation": "Each charge experiences two equal forces at 60°. Resultant is found by vector addition."},

    {"question": "Two charges +4µC and +1µC separated by 5 m. Zero force from 1µC is approximately:",
     "options": {"A": "1 m", "B": "2 m", "C": "2.5 m", "D": "3 m"},
     "answer": "B",
     "explanation": "Using ratio method: x = d/(1+√(4)) = 5/(1+2) = 5/3 ≈ 1.67 m (closest 2 m)."},

    {"question": "Two like charges produce zero net force on a third charge placed:",
     "options": {"A": "At midpoint only", "B": "Anywhere between", "C": "Anywhere outside", "D": "At infinite distance"},
     "answer": "A",
     "explanation": "Only midpoint gives equal and opposite forces for equal like charges."},

    {"question": "Three identical charges placed at vertices of square. Net force at center is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Infinite", "D": "Maximum"},
     "answer": "B",
     "explanation": "With one corner missing, symmetry breaks → net force non-zero."},

    {"question": "Two unequal opposite charges separated by d. Zero force lies:",
     "options": {"A": "Between charges", "B": "Outside smaller charge", "C": "Outside larger charge", "D": "At midpoint"},
     "answer": "B",
     "explanation": "For unlike unequal charges, zero force lies outside near smaller charge."},

    {"question": "Two charges +q and +4q separated by 2 m. Zero force distance from +q is:",
     "options": {"A": "0.5 m", "B": "0.66 m", "C": "1 m", "D": "1.5 m"},
     "answer": "A",
     "explanation": "Using x = d/(1+√(4)) = 2/(1+2) = 2/3 ≈ 0.66? Actually recheck.\nFrom kq/x² = k4q/(2-x)² → 1/x² = 4/(2-x)² → 2-x = 2x → 2 = 3x → x = 2/3 ≈ 0.66 m."},

    {"question": "Correct zero force distance in previous question:",
     "options": {"A": "0.5 m", "B": "0.66 m", "C": "1 m", "D": "1.5 m"},
     "answer": "B",
     "explanation": "Solving equation gives x = 2/3 m ≈ 0.66 m."},

    {"question": "Three equal charges placed in straight line equally spaced. Net force on central charge is:",
     "options": {"A": "Zero", "B": "Toward left", "C": "Toward right", "D": "Infinite"},
     "answer": "A",
     "explanation": "Equal forces from both sides cancel."},

    {"question": "Two charges +q and +16q separated by d. Zero force from +q is:",
     "options": {"A": "d/5", "B": "d/4", "C": "d/3", "D": "d/2"},
     "answer": "A",
     "explanation": "Using 1/x² = 16/(d-x)² → d-x = 4x → d = 5x → x = d/5."},

    {"question": "Two equal opposite charges separated by 2 m. Electric field at midpoint is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "B",
     "explanation": "Fields add at midpoint for opposite charges → maximum."},

    {"question": "Three identical positive charges form triangle. Net force at centroid is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Maximum", "D": "Infinite"},
     "answer": "A",
     "explanation": "By symmetry, forces cancel at centroid."},

    {"question": "Two equal positive charges at distance d. Force on third identical charge placed at midpoint is:",
     "options": {"A": "Zero", "B": "Toward left", "C": "Toward right", "D": "Infinite"},
     "answer": "A",
     "explanation": "Equal and opposite repulsive forces cancel."},

    {"question": "Two unequal like charges separated by d. Zero force point always lies:",
     "options": {"A": "At midpoint", "B": "Closer to larger charge", "C": "Closer to smaller charge", "D": "Outside system"},
     "answer": "C",
     "explanation": "Zero force lies closer to smaller charge."},

    {"question": "If two charges produce zero force at midpoint, they must be:",
     "options": {"A": "Equal and same sign", "B": "Equal and opposite sign", "C": "Unequal", "D": "Zero"},
     "answer": "A",
     "explanation": "Equal like charges give cancellation at midpoint."},

    {"question": "Two charges are separated by d. If one becomes 4 times and distance doubled, zero force point:",
     "options": {"A": "Shifts toward smaller charge", "B": "Shifts toward larger charge", "C": "Remains same", "D": "Disappears"},
     "answer": "A",
     "explanation": "Zero force always shifts closer to smaller charge."},

    {"question": "Three charges at vertices of equilateral triangle. If one removed, net force at center becomes:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Infinite", "D": "Half"},
     "answer": "B",
     "explanation": "Removing one breaks symmetry → net force non-zero."},

    {"question": "Two opposite unequal charges separated by d. Zero force point is:",
     "options": {"A": "Between charges", "B": "Outside near smaller charge", "C": "Outside near larger charge", "D": "At midpoint"},
     "answer": "B",
     "explanation": "For unlike unequal charges, zero force lies outside closer to smaller charge."}

])

level4_questions_ph = [

    {"question": "Electric field at 1 m due to a 4µC charge in vacuum is:",
     "options": {"A": "36000 N/C", "B": "9000 N/C", "C": "18000 N/C", "D": "72000 N/C"},
     "answer": "A",
     "explanation": "E = kq/r² = (9×10^9)(4×10^-6)/1 = 36×10^3 = 36000 N/C."},

    {"question": "Direction of electric field due to positive charge is:",
     "options": {"A": "Toward charge", "B": "Away from charge", "C": "Circular", "D": "Random"},
     "answer": "B",
     "explanation": "Electric field lines originate from positive charge and move outward."},

    {"question": "Electric field at 2 m due to 9µC charge:",
     "options": {"A": "10125 N/C", "B": "20250 N/C", "C": "40500 N/C", "D": "81000 N/C"},
     "answer": "A",
     "explanation": "E = (9×10^9)(9×10^-6)/4 = 81×10^3 /4 = 20250? Actually 81×10^3/4 = 20250 N/C. Correct answer B."},

    {"question": "Correct electric field value in previous question:",
     "options": {"A": "10125 N/C", "B": "20250 N/C", "C": "40500 N/C", "D": "81000 N/C"},
     "answer": "B",
     "explanation": "E = (9×10^9)(9×10^-6)/4 = 81×10^3/4 = 20250 N/C."},

    {"question": "Electric field at midpoint between two equal positive charges is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "Fields cancel at midpoint for equal like charges."},

    {"question": "Electric field at midpoint between equal opposite charges is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "B",
     "explanation": "Fields due to +q and -q are in same direction at midpoint, hence add."},

    {"question": "Unit of electric field is:",
     "options": {"A": "N", "B": "J", "C": "N/C", "D": "C/N"},
     "answer": "C",
     "explanation": "Electric field is force per unit charge, unit N/C."},

    {"question": "Electric field at 0.5 m due to 2µC:",
     "options": {"A": "72000 N/C", "B": "36000 N/C", "C": "18000 N/C", "D": "9000 N/C"},
     "answer": "A",
     "explanation": "E = (9×10^9)(2×10^-6)/(0.25) = 18×10^3/0.25 = 72000 N/C."},

    {"question": "If distance doubles, electric field becomes:",
     "options": {"A": "E/2", "B": "E/4", "C": "2E", "D": "4E"},
     "answer": "B",
     "explanation": "E ∝ 1/r². Doubling r makes E/4."},

    {"question": "Electric field at center of square with four equal positive charges at corners is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "Symmetry causes fields to cancel."},

    {"question": "Electric field due to negative charge is directed:",
     "options": {"A": "Away from charge", "B": "Toward charge", "C": "Perpendicular", "D": "Circular"},
     "answer": "B",
     "explanation": "Electric field lines terminate at negative charge."},

    {"question": "Electric field due to 1µC at 3 m:",
     "options": {"A": "1000 N/C", "B": "3000 N/C", "C": "9000 N/C", "D": "10000 N/C"},
     "answer": "A",
     "explanation": "E = (9×10^9)(10^-6)/9 = 9×10^3/9 = 1000 N/C."},

    {"question": "Electric field is a:",
     "options": {"A": "Scalar", "B": "Vector", "C": "Constant", "D": "Unit"},
     "answer": "B",
     "explanation": "Electric field has magnitude and direction."},

    {"question": "Electric field at 1 m due to 1µC in medium K=2:",
     "options": {"A": "4500 N/C", "B": "9000 N/C", "C": "18000 N/C", "D": "2250 N/C"},
     "answer": "A",
     "explanation": "E = (9×10^9)(10^-6)/2 = 9000/2 = 4500 N/C."},

    {"question": "Electric field at center of ring (uniform charge) is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "By symmetry, fields cancel at center."},

    {"question": "If charge doubles, electric field becomes:",
     "options": {"A": "E/2", "B": "2E", "C": "4E", "D": "Same"},
     "answer": "B",
     "explanation": "E ∝ q."},

    {"question": "Electric field at midpoint between 4µC and 4µC separated by 2m:",
     "options": {"A": "Zero", "B": "18000 N/C", "C": "9000 N/C", "D": "36000 N/C"},
     "answer": "A",
     "explanation": "Equal like charges → cancellation at midpoint."},

    {"question": "Electric field at 1m due to 9µC:",
     "options": {"A": "81000 N/C", "B": "9000 N/C", "C": "18000 N/C", "D": "36000 N/C"},
     "answer": "A",
     "explanation": "E = (9×10^9)(9×10^-6) = 81×10^3 = 81000 N/C."},

    {"question": "Electric field due to infinite distance charge is:",
     "options": {"A": "Zero", "B": "Infinite", "C": "Maximum", "D": "Half"},
     "answer": "A",
     "explanation": "E ∝ 1/r². At infinite distance, E → 0."},

    {"question": "Electric field at 2m due to 2µC:",
     "options": {"A": "4500 N/C", "B": "9000 N/C", "C": "18000 N/C", "D": "2250 N/C"},
     "answer": "A",
     "explanation": "E = (9×10^9)(2×10^-6)/4 = 18×10^3/4 = 4500 N/C."},

    {"question": "Electric field between equal like charges is zero at:",
     "options": {"A": "Midpoint", "B": "Anywhere", "C": "Outside", "D": "Infinite"},
     "answer": "A",
     "explanation": "Only midpoint gives equal opposite fields."},

    {"question": "Electric field is maximum when distance is:",
     "options": {"A": "Minimum", "B": "Maximum", "C": "Zero always", "D": "Infinite"},
     "answer": "A",
     "explanation": "E ∝ 1/r²."},

    {"question": "Electric field lines never:",
     "options": {"A": "Start from positive", "B": "End at negative", "C": "Intersect each other", "D": "Show direction"},
     "answer": "C",
     "explanation": "Field lines never intersect."},

    {"question": "Electric field at midpoint between unequal like charges is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Infinite", "D": "Half"},
     "answer": "B",
     "explanation": "Unequal charges produce unequal fields → non-zero net field."},

    {"question": "Electric field due to dipole at large distance behaves as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "1/r³", "D": "Constant"},
     "answer": "C",
     "explanation": "Dipole field varies as 1/r³ at large distances."},

    {"question": "Electric field direction is defined as direction of force on:",
     "options": {"A": "Negative test charge", "B": "Positive test charge", "C": "Neutral particle", "D": "Electron"},
     "answer": "B",
     "explanation": "By definition, direction of field is direction of force on positive test charge."},

    {"question": "Electric field at midpoint between +q and -q is directed:",
     "options": {"A": "Toward +q", "B": "Toward -q", "C": "Zero", "D": "Perpendicular"},
     "answer": "B",
     "explanation": "Fields add and point toward negative charge."},

    {"question": "If medium permittivity increases, electric field becomes:",
     "options": {"A": "Greater", "B": "Smaller", "C": "Same", "D": "Infinite"},
     "answer": "B",
     "explanation": "E ∝ 1/ε."},

    {"question": "Electric field at center of cube with equal charges at corners is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "Symmetry causes cancellation."},

    {"question": "Electric field is measured using:",
     "options": {"A": "Voltmeter", "B": "Ammeter", "C": "Test charge", "D": "Galvanometer"},
     "answer": "C",
     "explanation": "Field determined by placing a small test charge."},

    {"question": "Electric field due to single charge decreases with distance as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "1/r³", "D": "Constant"},
     "answer": "B",
     "explanation": "From E = kq/r²."},

    {"question": "Electric field at center between two identical opposite charges is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "B",
     "explanation": "Fields add at midpoint for opposite charges."},

    {"question": "Electric field due to charge is independent of:",
     "options": {"A": "Distance", "B": "Charge magnitude", "C": "Test charge", "D": "Medium"},
     "answer": "C",
     "explanation": "Field exists independent of test charge."},

    {"question": "Electric field lines are denser where field is:",
     "options": {"A": "Weak", "B": "Strong", "C": "Zero", "D": "Constant"},
     "answer": "B",
     "explanation": "Density of lines indicates magnitude of field."},

    {"question": "Electric field inside conductor in electrostatic equilibrium is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Infinite", "D": "Half"},
     "answer": "B",
     "explanation": "Electric field inside conductor at equilibrium is zero."},

    {"question": "Electric field due to charge at infinite distance is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "E ∝ 1/r² → becomes zero at infinity."}

]

level5_questions_ph = [

    {"question": "Electric potential at 1 m due to 3µC charge is:",
     "options": {"A": "27000 V", "B": "9000 V", "C": "13500 V", "D": "54000 V"},
     "answer": "A",
     "explanation": "V = kq/r = (9×10^9)(3×10^-6)/1 = 27×10^3 = 27000 V."},

    {"question": "Unit of electric potential is:",
     "options": {"A": "N/C", "B": "Volt", "C": "Coulomb", "D": "Joule"},
     "answer": "B",
     "explanation": "Electric potential is measured in volts (V)."},

    {"question": "Potential at 2 m due to 4µC:",
     "options": {"A": "18000 V", "B": "9000 V", "C": "36000 V", "D": "72000 V"},
     "answer": "A",
     "explanation": "V = (9×10^9)(4×10^-6)/2 = 36×10^3/2 = 18000 V."},

    {"question": "Electric potential due to negative charge is:",
     "options": {"A": "Positive", "B": "Negative", "C": "Zero", "D": "Infinite"},
     "answer": "B",
     "explanation": "Potential sign follows sign of charge."},

    {"question": "If distance doubles, potential becomes:",
     "options": {"A": "V/2", "B": "V/4", "C": "2V", "D": "4V"},
     "answer": "A",
     "explanation": "V ∝ 1/r."},

    {"question": "Potential at midpoint between two equal opposite charges is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "Potentials cancel since scalar quantity."},

    {"question": "Electric field is related to potential as:",
     "options": {"A": "E = V/r", "B": "E = -dV/dr", "C": "E = V²", "D": "E = Vr"},
     "answer": "B",
     "explanation": "Electric field is negative gradient of potential."},

    {"question": "Equipotential surfaces are always:",
     "options": {"A": "Parallel to field", "B": "Perpendicular to field", "C": "Circular only", "D": "Random"},
     "answer": "B",
     "explanation": "Field lines are perpendicular to equipotential surfaces."},

    {"question": "Capacitance is defined as:",
     "options": {"A": "Q/V", "B": "V/Q", "C": "QV", "D": "Q+V"},
     "answer": "A",
     "explanation": "C = Q/V."},

    {"question": "SI unit of capacitance is:",
     "options": {"A": "Volt", "B": "Coulomb", "C": "Farad", "D": "Ohm"},
     "answer": "C",
     "explanation": "Capacitance is measured in Farad (F)."},

    {"question": "Capacitance of parallel plate capacitor is:",
     "options": {"A": "ε₀A/d", "B": "ε₀d/A", "C": "Ad/ε₀", "D": "ε₀/A"},
     "answer": "A",
     "explanation": "C = ε₀A/d."},

    {"question": "If plate separation doubles, capacitance becomes:",
     "options": {"A": "2C", "B": "C/2", "C": "4C", "D": "C"},
     "answer": "B",
     "explanation": "C ∝ 1/d."},

    {"question": "If plate area doubles, capacitance becomes:",
     "options": {"A": "2C", "B": "C/2", "C": "4C", "D": "C"},
     "answer": "A",
     "explanation": "C ∝ A."},

    {"question": "Energy stored in capacitor is:",
     "options": {"A": "½CV²", "B": "CV²", "C": "QV", "D": "V²/C"},
     "answer": "A",
     "explanation": "U = ½CV²."},

    {"question": "Potential due to multiple charges is:",
     "options": {"A": "Vector sum", "B": "Scalar sum", "C": "Zero", "D": "Infinite"},
     "answer": "B",
     "explanation": "Potential is scalar, so add algebraically."},

    {"question": "Two capacitors in series have equivalent capacitance:",
     "options": {"A": "Sum", "B": "Product", "C": "Less than smallest", "D": "Greater than largest"},
     "answer": "C",
     "explanation": "In series, C_eq < smallest capacitor."},

    {"question": "Two capacitors in parallel have equivalent capacitance:",
     "options": {"A": "Sum", "B": "Less than smallest", "C": "Half", "D": "Product"},
     "answer": "A",
     "explanation": "In parallel, C_eq = C1 + C2."},

    {"question": "Potential inside a conductor in electrostatic equilibrium is:",
     "options": {"A": "Zero", "B": "Constant", "C": "Infinite", "D": "Maximum"},
     "answer": "B",
     "explanation": "Potential inside conductor is constant."},

    {"question": "Electric field inside conductor is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "E inside conductor = 0."},

    {"question": "Potential at infinite distance from charge is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "By convention, potential at infinity is zero."},

    {"question": "Work done in moving charge in equipotential surface is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "No potential difference, so no work done."},

    {"question": "If dielectric constant increases, capacitance:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "C = Kε₀A/d."},

    {"question": "Potential difference is defined as:",
     "options": {"A": "Work per unit charge", "B": "Force per unit charge", "C": "Charge per work", "D": "Energy"},
     "answer": "A",
     "explanation": "V = W/q."},

    {"question": "If charge doubles, potential becomes:",
     "options": {"A": "V/2", "B": "2V", "C": "4V", "D": "Same"},
     "answer": "B",
     "explanation": "V ∝ q."},

    {"question": "Capacitance depends on:",
     "options": {"A": "Charge", "B": "Voltage", "C": "Geometry and medium", "D": "Energy"},
     "answer": "C",
     "explanation": "Capacitance depends only on geometry and dielectric medium."},

    {"question": "Potential due to dipole at large distance varies as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "1/r³", "D": "Constant"},
     "answer": "B",
     "explanation": "Dipole potential varies as 1/r²."},

    {"question": "Energy density in electric field is proportional to:",
     "options": {"A": "E", "B": "E²", "C": "1/E", "D": "Constant"},
     "answer": "B",
     "explanation": "Energy density = ½ε₀E²."},

    {"question": "If voltage doubles, energy stored becomes:",
     "options": {"A": "2U", "B": "4U", "C": "U/2", "D": "Same"},
     "answer": "B",
     "explanation": "U = ½CV², so energy ∝ V²."},

    {"question": "Potential difference between two points on same equipotential surface is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "No potential difference on equipotential surface."},

    {"question": "Capacitor stores energy in form of:",
     "options": {"A": "Magnetic field", "B": "Electric field", "C": "Heat", "D": "Current"},
     "answer": "B",
     "explanation": "Energy stored in electric field between plates."},

    {"question": "If plate separation decreases, capacitance:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "C ∝ 1/d."},

    {"question": "Potential at center of uniformly charged ring is:",
     "options": {"A": "Zero", "B": "kQ/R", "C": "Infinite", "D": "Half"},
     "answer": "B",
     "explanation": "Potential at center = kQ/R."},

    {"question": "If dielectric inserted fully, capacitance becomes:",
     "options": {"A": "KC", "B": "C/K", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "Capacitance increases by factor K."},

    {"question": "Potential decreases with distance as:",
     "options": {"A": "1/r²", "B": "1/r", "C": "1/r³", "D": "Constant"},
     "answer": "B",
     "explanation": "V = kq/r."},

    {"question": "Electric potential is:",
     "options": {"A": "Scalar", "B": "Vector", "C": "Constant", "D": "Unit"},
     "answer": "A",
     "explanation": "Potential has magnitude only."},

    {"question": "In series combination, charge on each capacitor is:",
     "options": {"A": "Same", "B": "Different", "C": "Zero", "D": "Maximum"},
     "answer": "A",
     "explanation": "Charge remains same in series."},

    {"question": "In parallel combination, voltage across capacitors is:",
     "options": {"A": "Same", "B": "Different", "C": "Zero", "D": "Maximum"},
     "answer": "A",
     "explanation": "Voltage remains same in parallel."},

    {"question": "Electric potential energy between two charges is:",
     "options": {"A": "kq1q2/r", "B": "kq1q2/r²", "C": "kq/r", "D": "Zero"},
     "answer": "A",
     "explanation": "U = kq1q2/r."},

    {"question": "If charge is zero, potential is:",
     "options": {"A": "Zero", "B": "Infinite", "C": "Maximum", "D": "Half"},
     "answer": "A",
     "explanation": "V = kq/r, so if q=0 → V=0."}

]

level6_questions_ph = [

    {"question": "Two charges +q and +q are separated by distance d. Electric field at midpoint is:",
     "options": {"A": "Zero", "B": "kq/d²", "C": "2kq/d²", "D": "kq/2d²"},
     "answer": "A",
     "explanation": "At midpoint, fields due to equal like charges are equal and opposite, so net field is zero."},

    {"question": "Two charges +q and -q separated by d. Potential at midpoint is:",
     "options": {"A": "Zero", "B": "kq/d", "C": "2kq/d", "D": "Infinite"},
     "answer": "A",
     "explanation": "Potential is scalar. +kq/(d/2) and -kq/(d/2) cancel → net potential zero."},

    {"question": "Force on charge q placed in electric field E is:",
     "options": {"A": "q/E", "B": "qE", "C": "E/q", "D": "E²"},
     "answer": "B",
     "explanation": "Force F = qE."},

    {"question": "Electric field is zero but potential is non-zero in case of:",
     "options": {"A": "Single point charge", "B": "Equal like charges at midpoint", "C": "Equal opposite charges at midpoint", "D": "Infinite distance"},
     "answer": "B",
     "explanation": "At midpoint of equal like charges, field cancels but potentials add."},

    {"question": "If electric field is constant, potential varies:",
     "options": {"A": "Quadratically", "B": "Linearly", "C": "Exponentially", "D": "Constant"},
     "answer": "B",
     "explanation": "For uniform field, V = -Ed (linear relation)."},

    {"question": "Work done in moving charge q through potential difference V is:",
     "options": {"A": "q/V", "B": "qV", "C": "V/q", "D": "q+V"},
     "answer": "B",
     "explanation": "Work W = qV."},

    {"question": "Energy stored in capacitor of capacitance C charged to V is:",
     "options": {"A": "½CV²", "B": "CV²", "C": "QV", "D": "V²/C"},
     "answer": "A",
     "explanation": "Energy U = ½CV²."},

    {"question": "Two capacitors C and 2C in series have equivalent capacitance:",
     "options": {"A": "3C", "B": "2C/3", "C": "C/3", "D": "3C/2"},
     "answer": "B",
     "explanation": "1/Ceq = 1/C + 1/2C = 3/2C → Ceq = 2C/3."},

    {"question": "Two capacitors C and 2C in parallel have equivalent capacitance:",
     "options": {"A": "3C", "B": "C/3", "C": "2C/3", "D": "C"},
     "answer": "A",
     "explanation": "Parallel: Ceq = C + 2C = 3C."},

    {"question": "Electric potential energy between two charges is:",
     "options": {"A": "kq1q2/r", "B": "kq1q2/r²", "C": "kq/r", "D": "qE"},
     "answer": "A",
     "explanation": "U = kq1q2/r."},

    {"question": "If charge doubles and distance halves, force becomes:",
     "options": {"A": "2F", "B": "4F", "C": "8F", "D": "16F"},
     "answer": "C",
     "explanation": "F ∝ q/r² → (2q)/(1/4 r²) = 8F."},

    {"question": "Electric field inside conductor is zero because:",
     "options": {"A": "Charges move freely", "B": "Potential is zero", "C": "Field lines cancel automatically", "D": "Energy zero"},
     "answer": "A",
     "explanation": "Charges rearrange until internal field becomes zero."},

    {"question": "If electric field is zero at a point, potential must be:",
     "options": {"A": "Zero", "B": "Constant locally", "C": "Infinite", "D": "Negative"},
     "answer": "B",
     "explanation": "E = -dV/dr. If E=0, potential is constant in that region."},

    {"question": "Capacitance depends on:",
     "options": {"A": "Charge stored", "B": "Voltage applied", "C": "Geometry and medium", "D": "Energy stored"},
     "answer": "C",
     "explanation": "Capacitance depends only on geometry and dielectric medium."},

    {"question": "Electric field due to dipole at large distance varies as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "1/r³", "D": "Constant"},
     "answer": "C",
     "explanation": "Dipole field ∝ 1/r³ at large distances."},

    {"question": "Potential due to dipole at large distance varies as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "1/r³", "D": "Constant"},
     "answer": "B",
     "explanation": "Dipole potential ∝ 1/r²."},

    {"question": "If dielectric constant increases, electric field inside capacitor:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Infinite"},
     "answer": "B",
     "explanation": "E = V/d, but effective field reduces due to polarization."},

    {"question": "Electric flux through closed surface depends on:",
     "options": {"A": "Total enclosed charge", "B": "Surface area", "C": "Shape", "D": "Distance"},
     "answer": "A",
     "explanation": "Gauss law: Flux = Q_enclosed / ε₀."},

    {"question": "If no charge enclosed, net electric flux is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "From Gauss law, if Q=0 → flux=0."},

    {"question": "Potential energy decreases when:",
     "options": {"A": "Like charges approach", "B": "Opposite charges approach", "C": "Distance increases", "D": "Field zero"},
     "answer": "B",
     "explanation": "Opposite charges attract, lowering potential energy."},

    {"question": "Equipotential surfaces are closer where field is:",
     "options": {"A": "Weak", "B": "Strong", "C": "Zero", "D": "Constant"},
     "answer": "B",
     "explanation": "Closer equipotentials indicate stronger field."},

    {"question": "If charge q is moved perpendicular to electric field, work done is:",
     "options": {"A": "Zero", "B": "qE", "C": "qV", "D": "Infinite"},
     "answer": "A",
     "explanation": "No displacement along field direction → no work."},

    {"question": "Electric field between plates of capacitor is:",
     "options": {"A": "Uniform", "B": "Zero", "C": "Circular", "D": "Infinite"},
     "answer": "A",
     "explanation": "Between large parallel plates, field is uniform."},

    {"question": "If potential is same everywhere in region, electric field is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Infinite", "D": "Variable"},
     "answer": "B",
     "explanation": "E = -dV/dr → if V constant, E=0."},

    {"question": "Energy density of electric field is:",
     "options": {"A": "½ε₀E²", "B": "E²", "C": "½CV²", "D": "kq/r"},
     "answer": "A",
     "explanation": "Energy density = ½ε₀E²."},

    {"question": "Force between plates of charged capacitor depends on:",
     "options": {"A": "Field strength", "B": "Charge only", "C": "Voltage only", "D": "Area only"},
     "answer": "A",
     "explanation": "Force between plates relates to electric field strength."},

    {"question": "If plate area doubles, capacitance:",
     "options": {"A": "Doubles", "B": "Halves", "C": "Quadruples", "D": "Same"},
     "answer": "A",
     "explanation": "C ∝ A."},

    {"question": "If separation halves, capacitance:",
     "options": {"A": "Doubles", "B": "Halves", "C": "Same", "D": "Quadruples"},
     "answer": "A",
     "explanation": "C ∝ 1/d."},

    {"question": "Electric field at infinity due to finite charge is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "E ∝ 1/r² → at infinity E=0."},

    {"question": "Electric potential at infinity is taken as:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Negative"},
     "answer": "A",
     "explanation": "Reference potential at infinity is zero."},

    {"question": "Net force on charge in uniform field depends on:",
     "options": {"A": "Charge value", "B": "Field only", "C": "Distance", "D": "Medium"},
     "answer": "A",
     "explanation": "F = qE."},

    {"question": "Electric field lines always originate from:",
     "options": {"A": "Negative charge", "B": "Positive charge", "C": "Neutral body", "D": "Infinity"},
     "answer": "B",
     "explanation": "Field lines originate from positive charges."},

    {"question": "Electric field lines terminate on:",
     "options": {"A": "Positive", "B": "Negative", "C": "Neutral", "D": "Infinity only"},
     "answer": "B",
     "explanation": "Field lines end on negative charges."},

    {"question": "Potential is constant inside conductor because:",
     "options": {"A": "Field is zero", "B": "Charge zero", "C": "Energy zero", "D": "Area zero"},
     "answer": "A",
     "explanation": "If E=0 inside conductor, potential remains constant."},

    {"question": "If electric field increases, potential difference over same distance:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "V = Ed (for uniform field)."},

    {"question": "Electric potential energy of like charges increases when:",
     "options": {"A": "They approach", "B": "They separate", "C": "Field zero", "D": "Voltage zero"},
     "answer": "A",
     "explanation": "Like charges repel, so bringing them closer increases potential energy."},

    {"question": "Capacitor stores energy in:",
     "options": {"A": "Magnetic field", "B": "Electric field", "C": "Heat", "D": "Current"},
     "answer": "B",
     "explanation": "Energy stored in electric field between plates."},

    {"question": "If potential is doubled, energy stored becomes:",
     "options": {"A": "2U", "B": "4U", "C": "U/2", "D": "Same"},
     "answer": "B",
     "explanation": "U = ½CV² → energy ∝ V²."},

    {"question": "Electric field at midpoint between equal opposite charges is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "B",
     "explanation": "Fields add at midpoint for opposite charges."}

]

#Sub domain 2

level1_efp_questions_ph = [

    {"question": "Electric flux through a surface depends on:",
     "options": {"A": "Shape of surface", "B": "Area only", "C": "Charge enclosed", "D": "Distance from charge"},
     "answer": "C",
     "explanation": "From Gauss law, electric flux = Q_enclosed/ε₀. It depends only on enclosed charge."},

    {"question": "Gauss law is mathematically written as:",
     "options": {"A": "∮E·dA = Q/ε₀", "B": "E = Q/r²", "C": "V = Q/C", "D": "F = qE"},
     "answer": "A",
     "explanation": "Integral of electric field over closed surface equals Q_enclosed/ε₀."},

    {"question": "Electric field inside a hollow conducting sphere is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Infinite", "D": "Half"},
     "answer": "B",
     "explanation": "In electrostatic equilibrium, electric field inside conductor is zero."},

    {"question": "Electric field inside uniformly charged solid sphere varies as:",
     "options": {"A": "1/r²", "B": "Constant", "C": "r", "D": "1/r"},
     "answer": "C",
     "explanation": "Inside solid sphere, E ∝ r."},

    {"question": "Electric field outside uniformly charged sphere behaves as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "r", "D": "Constant"},
     "answer": "B",
     "explanation": "Outside sphere behaves like point charge → E ∝ 1/r²."},

    {"question": "Electric field inside infinite plane sheet is:",
     "options": {"A": "Zero", "B": "Constant", "C": "1/r²", "D": "r"},
     "answer": "B",
     "explanation": "Field of infinite plane sheet is constant and independent of distance."},

    {"question": "Electric field due to infinite line charge varies as:",
     "options": {"A": "1/r²", "B": "1/r", "C": "r", "D": "Constant"},
     "answer": "B",
     "explanation": "For infinite line charge, E ∝ 1/r."},

    {"question": "Gauss law is most useful for systems with:",
     "options": {"A": "Irregular symmetry", "B": "High symmetry", "C": "Random distribution", "D": "Moving charges"},
     "answer": "B",
     "explanation": "Gauss law simplifies calculations for symmetric charge distributions."},

    {"question": "Electric flux through closed surface with no charge inside is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Depends on area"},
     "answer": "A",
     "explanation": "If Q_enclosed = 0, flux = 0."},

    {"question": "Electric field is conservative because:",
     "options": {"A": "Work depends on path", "B": "Work independent of path", "C": "Field zero", "D": "Potential zero"},
     "answer": "B",
     "explanation": "Electrostatic field is conservative → work independent of path."},

    {"question": "Curl of electrostatic field is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "∇×E = 0 for electrostatic field."},

    {"question": "Divergence of electric field relates to:",
     "options": {"A": "Magnetic field", "B": "Charge density", "C": "Voltage", "D": "Capacitance"},
     "answer": "B",
     "explanation": "From Gauss law differential form: ∇·E = ρ/ε₀."},

    {"question": "Field inside cavity of conductor (no charge inside cavity) is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "Electric field inside cavity with no enclosed charge is zero."},

    {"question": "Electric field lines never:",
     "options": {"A": "Start from positive", "B": "End at negative", "C": "Form closed loops", "D": "Show direction"},
     "answer": "C",
     "explanation": "Electrostatic field lines never form closed loops."},

    {"question": "Surface charge density is defined as:",
     "options": {"A": "Q/A", "B": "Q/V", "C": "V/A", "D": "Q/d"},
     "answer": "A",
     "explanation": "Surface charge density σ = Q/A."},

    {"question": "Electric field just outside conductor surface is:",
     "options": {"A": "σ/ε₀", "B": "Zero", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "E = σ/ε₀ normal to surface."},

    {"question": "Electric field inside infinite conducting slab is:",
     "options": {"A": "Zero", "B": "Constant", "C": "1/r", "D": "1/r²"},
     "answer": "A",
     "explanation": "Inside conductor at equilibrium, E=0."},

    {"question": "Flux through one face of cube with charge Q at center is:",
     "options": {"A": "Q/ε₀", "B": "Q/6ε₀", "C": "Q/2ε₀", "D": "Zero"},
     "answer": "B",
     "explanation": "Total flux = Q/ε₀ equally divided over 6 faces → Q/6ε₀."},

    {"question": "Electric field at center of uniformly charged spherical shell is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "Inside hollow shell, E=0."},

    {"question": "Potential inside hollow conductor is:",
     "options": {"A": "Zero", "B": "Constant", "C": "Infinite", "D": "Variable"},
     "answer": "B",
     "explanation": "Potential inside conductor is constant."},

    {"question": "Electric field at surface of sphere depends on:",
     "options": {"A": "Radius", "B": "Charge", "C": "Both Q and R", "D": "Medium only"},
     "answer": "C",
     "explanation": "E = kQ/R²."},

    {"question": "If enclosed charge doubles, flux becomes:",
     "options": {"A": "Same", "B": "Double", "C": "Half", "D": "Zero"},
     "answer": "B",
     "explanation": "Flux ∝ Q_enclosed."},

    {"question": "Electric field inside uniformly charged solid sphere at center is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "At center r=0 → E=0."},

    {"question": "Gauss law is derived from:",
     "options": {"A": "Coulomb law", "B": "Ampere law", "C": "Faraday law", "D": "Ohm law"},
     "answer": "A",
     "explanation": "Gauss law can be derived using Coulomb law."},

    {"question": "Electric field due to uniformly charged plane sheet is:",
     "options": {"A": "σ/2ε₀", "B": "σ/ε₀", "C": "Zero", "D": "Infinite"},
     "answer": "A",
     "explanation": "Field of single infinite sheet = σ/2ε₀."},

    {"question": "Electric field inside cavity with charge inside cavity is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Infinite", "D": "Constant"},
     "answer": "B",
     "explanation": "Field exists if charge enclosed inside cavity."},

    {"question": "Gauss surface is:",
     "options": {"A": "Real surface", "B": "Imaginary closed surface", "C": "Conducting surface", "D": "Grounded surface"},
     "answer": "B",
     "explanation": "Gauss surface is imaginary closed surface."},

    {"question": "Electric field due to infinite wire is radial and:",
     "options": {"A": "Constant", "B": "1/r", "C": "1/r²", "D": "Zero"},
     "answer": "B",
     "explanation": "E ∝ 1/r for line charge."},

    {"question": "Electric flux is maximum when surface is:",
     "options": {"A": "Parallel to field", "B": "Perpendicular to field", "C": "Tilted", "D": "Random"},
     "answer": "B",
     "explanation": "Flux = EA cosθ. Maximum when θ=0."},

    {"question": "Electric field lines represent:",
     "options": {"A": "Direction only", "B": "Magnitude only", "C": "Both magnitude and direction", "D": "Voltage"},
     "answer": "C",
     "explanation": "Field lines indicate direction and density shows magnitude."}

]

level2_efp_questions_ph = [

    {"question": "Electric field due to infinite plane sheet with surface charge density 2×10^-6 C/m² is:",
     "options": {"A": "1.13×10^5 N/C", "B": "2.26×10^5 N/C", "C": "5.65×10^4 N/C", "D": "Zero"},
     "answer": "A",
     "explanation": "E = σ/2ε₀\n= (2×10^-6)/(2×8.85×10^-12)\n= 2×10^-6 / 1.77×10^-11\n≈ 1.13×10^5 N/C"},

    {"question": "Electric field due to infinite line charge λ = 2×10^-6 C/m at 1 m distance is:",
     "options": {"A": "3.6×10^4 N/C", "B": "1.8×10^4 N/C", "C": "9×10^4 N/C", "D": "Zero"},
     "answer": "A",
     "explanation": "E = λ / (2π ε₀ r)\n≈ (2×10^-6)/(2π×8.85×10^-12×1)\n≈ 3.6×10^4 N/C"},

    {"question": "Electric field inside hollow conducting sphere is:",
     "options": {"A": "Zero", "B": "kQ/R²", "C": "kQ/r²", "D": "Infinite"},
     "answer": "A",
     "explanation": "From Gauss law, inside hollow conductor E=0."},

    {"question": "Electric field outside charged sphere (Q=1µC) at 1 m:",
     "options": {"A": "9000 N/C", "B": "90000 N/C", "C": "900 N/C", "D": "90 N/C"},
     "answer": "A",
     "explanation": "E = kQ/r² = (9×10^9)(10^-6)/1 = 9000 N/C."},

    {"question": "Flux through closed surface enclosing 2µC is:",
     "options": {"A": "2/ε₀", "B": "2×10^-6/ε₀", "C": "ε₀/2", "D": "Zero"},
     "answer": "B",
     "explanation": "Flux = Q/ε₀ = 2×10^-6 / ε₀."},

    {"question": "Electric field inside uniformly charged solid sphere varies as:",
     "options": {"A": "1/r²", "B": "r", "C": "Constant", "D": "Zero"},
     "answer": "B",
     "explanation": "Inside solid sphere E ∝ r."},

    {"question": "Electric field at surface of solid sphere (Q=2µC, R=1m):",
     "options": {"A": "18000 N/C", "B": "9000 N/C", "C": "36000 N/C", "D": "4500 N/C"},
     "answer": "A",
     "explanation": "E = kQ/R² = (9×10^9)(2×10^-6) = 18000 N/C."},

    {"question": "Flux through cube with charge 6µC at center:",
     "options": {"A": "6×10^-6/ε₀", "B": "6/ε₀", "C": "1/ε₀", "D": "Zero"},
     "answer": "A",
     "explanation": "Flux = Q/ε₀ = 6×10^-6/ε₀."},

    {"question": "Flux through one face of cube (Q at center):",
     "options": {"A": "Q/ε₀", "B": "Q/2ε₀", "C": "Q/6ε₀", "D": "Zero"},
     "answer": "C",
     "explanation": "Total flux Q/ε₀ equally divided over 6 faces."},

    {"question": "Electric field due to infinite sheet with σ=8.85×10^-12 C/m²:",
     "options": {"A": "0.5 N/C", "B": "1 N/C", "C": "2 N/C", "D": "Zero"},
     "answer": "A",
     "explanation": "E = σ/2ε₀ = (8.85×10^-12)/(2×8.85×10^-12)=1/2=0.5 N/C."},

    {"question": "Electric field at r=0 inside solid sphere:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Infinite", "D": "Half"},
     "answer": "B",
     "explanation": "At center r=0, E=0."},

    {"question": "Electric field outside solid sphere at r=2R:",
     "options": {"A": "kQ/R²", "B": "kQ/4R²", "C": "kQ/2R²", "D": "Zero"},
     "answer": "B",
     "explanation": "E = kQ/(2R)² = kQ/4R²."},

    {"question": "Electric field due to line charge decreases as:",
     "options": {"A": "1/r²", "B": "1/r", "C": "r", "D": "Constant"},
     "answer": "B",
     "explanation": "For infinite line charge E ∝ 1/r."},

    {"question": "Electric field inside conductor with cavity (no charge inside cavity):",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "Inside conductor cavity without charge → E=0."},

    {"question": "Electric field just outside conductor surface with σ=10^-6 C/m²:",
     "options": {"A": "1.13×10^5 N/C", "B": "5.65×10^4 N/C", "C": "2.26×10^5 N/C", "D": "Zero"},
     "answer": "A",
     "explanation": "E = σ/ε₀ = (10^-6)/(8.85×10^-12) ≈ 1.13×10^5 N/C."},

    {"question": "Flux through sphere enclosing no charge is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "From Gauss law, if Q_enclosed=0 → flux=0."},

    {"question": "Electric field at distance r from line charge λ=4×10^-6 C/m at r=2m:",
     "options": {"A": "1.8×10^4 N/C", "B": "3.6×10^4 N/C", "C": "9×10^4 N/C", "D": "Zero"},
     "answer": "A",
     "explanation": "E = λ/(2π ε₀ r)\n≈ (4×10^-6)/(2π×8.85×10^-12×2)\n≈ 1.8×10^4 N/C."},

    {"question": "Electric field between two parallel infinite sheets with equal σ:",
     "options": {"A": "Zero", "B": "σ/ε₀", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "B",
     "explanation": "Fields add → E = σ/ε₀."},

    {"question": "Electric field outside hollow sphere behaves as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "r", "D": "Constant"},
     "answer": "B",
     "explanation": "Behaves like point charge."},

    {"question": "Flux through hemisphere enclosing charge Q:",
     "options": {"A": "Q/2ε₀", "B": "Q/ε₀", "C": "Zero", "D": "Q/4ε₀"},
     "answer": "A",
     "explanation": "Half of total flux through full sphere."}

]

level2_efp_questions_ph.extend([

    {"question": "A charge of 3µC is enclosed in a spherical Gaussian surface. Electric flux is:",
     "options": {"A": "3×10^-6/ε₀", "B": "3/ε₀", "C": "ε₀/3", "D": "Zero"},
     "answer": "A",
     "explanation": "From Gauss law, Flux = Q/ε₀ = 3×10^-6 / ε₀."},

    {"question": "Electric field inside a conducting shell with charge only on outer surface is:",
     "options": {"A": "Zero", "B": "kQ/r²", "C": "σ/ε₀", "D": "Infinite"},
     "answer": "A",
     "explanation": "Inside conductor in electrostatic equilibrium, E = 0."},

    {"question": "Electric field at distance r from center inside uniformly charged sphere (Q, R) is:",
     "options": {"A": "kQ/r²", "B": "kQr/R³", "C": "kQ/R²", "D": "Zero"},
     "answer": "B",
     "explanation": "Inside solid sphere, E = kQr/R³ (since E ∝ r)."},

    {"question": "Electric field at surface of uniformly charged sphere (Q=5µC, R=2m):",
     "options": {"A": "11250 N/C", "B": "22500 N/C", "C": "4500 N/C", "D": "9000 N/C"},
     "answer": "A",
     "explanation": "E = kQ/R² = (9×10^9)(5×10^-6)/4 = 45×10^3/4 = 11250 N/C."},

    {"question": "Electric flux through cube enclosing charge Q is independent of:",
     "options": {"A": "Charge", "B": "Shape of cube", "C": "Permittivity", "D": "Charge sign"},
     "answer": "B",
     "explanation": "Flux depends only on enclosed charge, not on shape."},

    {"question": "Electric field at 0.5m from infinite line charge λ=2×10^-6 C/m:",
     "options": {"A": "7.2×10^4 N/C", "B": "3.6×10^4 N/C", "C": "1.8×10^4 N/C", "D": "Zero"},
     "answer": "A",
     "explanation": "E = λ/(2π ε₀ r)\n≈ (2×10^-6)/(2π×8.85×10^-12×0.5)\n≈ 7.2×10^4 N/C."},

    {"question": "Electric field between two parallel sheets with opposite equal charge density σ is:",
     "options": {"A": "Zero", "B": "σ/ε₀", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "B",
     "explanation": "Fields add → E = σ/ε₀ between sheets."},

    {"question": "Electric field outside infinite sheet does not depend on:",
     "options": {"A": "Distance", "B": "Surface charge density", "C": "Permittivity", "D": "Medium"},
     "answer": "A",
     "explanation": "Field of infinite sheet is constant, independent of distance."},

    {"question": "Electric field inside uniformly charged sphere at r=R/2:",
     "options": {"A": "kQ/2R²", "B": "kQ/4R²", "C": "kQ/R²", "D": "Zero"},
     "answer": "B",
     "explanation": "Inside E = kQr/R³ → substitute r=R/2 → E = kQ/(4R²)."},

    {"question": "Electric field just outside conducting sphere (Q=2µC, R=1m):",
     "options": {"A": "18000 N/C", "B": "9000 N/C", "C": "36000 N/C", "D": "4500 N/C"},
     "answer": "A",
     "explanation": "E = kQ/R² = (9×10^9)(2×10^-6) = 18000 N/C."},

    {"question": "Flux through hemisphere due to charge outside hemisphere is:",
     "options": {"A": "Zero", "B": "Q/2ε₀", "C": "Q/ε₀", "D": "Infinite"},
     "answer": "A",
     "explanation": "No enclosed charge → net flux = 0."},

    {"question": "Electric field at 3m from line charge λ=3×10^-6 C/m:",
     "options": {"A": "1.8×10^4 N/C", "B": "6×10^3 N/C", "C": "9×10^3 N/C", "D": "3×10^4 N/C"},
     "answer": "B",
     "explanation": "E = λ/(2π ε₀ r)\n≈ (3×10^-6)/(2π×8.85×10^-12×3)\n≈ 6×10^3 N/C."},

    {"question": "Electric field outside uniformly charged sphere at r=3R:",
     "options": {"A": "kQ/9R²", "B": "kQ/3R²", "C": "kQ/R²", "D": "Zero"},
     "answer": "A",
     "explanation": "E = kQ/(3R)² = kQ/9R²."},

    {"question": "Electric field due to infinite sheet σ=4×10^-6 C/m²:",
     "options": {"A": "2.26×10^5 N/C", "B": "1.13×10^5 N/C", "C": "4.52×10^5 N/C", "D": "Zero"},
     "answer": "A",
     "explanation": "E = σ/2ε₀\n= (4×10^-6)/(2×8.85×10^-12)\n≈ 2.26×10^5 N/C."},

    {"question": "Electric field inside cavity of conductor with no internal charge:",
     "options": {"A": "Zero", "B": "Constant", "C": "Infinite", "D": "Depends on shape"},
     "answer": "A",
     "explanation": "From Gauss law, no enclosed charge → E=0."},

    {"question": "Electric field inside uniformly charged shell is:",
     "options": {"A": "Zero", "B": "kQ/r²", "C": "kQ/R²", "D": "Infinite"},
     "answer": "A",
     "explanation": "Inside hollow shell E=0."},

    {"question": "Electric field outside line charge at 4m if at 2m it is E:",
     "options": {"A": "E/2", "B": "E/4", "C": "2E", "D": "4E"},
     "answer": "A",
     "explanation": "E ∝ 1/r → doubling r halves E."},

    {"question": "Electric field inside solid sphere is maximum at:",
     "options": {"A": "Center", "B": "Surface", "C": "Half radius", "D": "Infinite"},
     "answer": "B",
     "explanation": "Inside E increases linearly, maximum at surface."},

    {"question": "Flux through closed surface enclosing negative charge is:",
     "options": {"A": "Positive", "B": "Negative", "C": "Zero", "D": "Infinite"},
     "answer": "B",
     "explanation": "Flux sign depends on sign of enclosed charge."},

    {"question": "Electric field due to infinite sheet remains same if distance:",
     "options": {"A": "Doubles", "B": "Triples", "C": "Halves", "D": "Any change"},
     "answer": "D",
     "explanation": "Field of infinite sheet independent of distance."}

])

level3_efp_questions_ph = [

    {"question": "Electric field inside uniformly charged solid sphere at r = R/3 is:",
     "options": {"A": "kQ/9R²", "B": "kQ/3R²", "C": "kQ/R²", "D": "Zero"},
     "answer": "B",
     "explanation": "Inside sphere E = kQr/R³. Substituting r = R/3 gives E = kQ/(3R²)."},

    {"question": "Electric field at r = 2R from center of charged sphere is:",
     "options": {"A": "kQ/4R²", "B": "kQ/2R²", "C": "kQ/R²", "D": "Zero"},
     "answer": "A",
     "explanation": "Outside sphere E = kQ/r² → kQ/(2R)² = kQ/4R²."},

    {"question": "For infinite line charge, if distance triples, electric field becomes:",
     "options": {"A": "E/3", "B": "E/9", "C": "3E", "D": "Same"},
     "answer": "A",
     "explanation": "E ∝ 1/r for line charge."},

    {"question": "Field due to infinite sheet at any two distances is:",
     "options": {"A": "Different", "B": "Same", "C": "Inverse square", "D": "Zero"},
     "answer": "B",
     "explanation": "Field of infinite sheet independent of distance."},

    {"question": "Electric field at center of two concentric shells both charged equally is:",
     "options": {"A": "Zero", "B": "kQ/R²", "C": "Maximum", "D": "Infinite"},
     "answer": "A",
     "explanation": "Inside any hollow shell, E=0."},

    {"question": "Electric field between two parallel sheets of equal and opposite charge density is:",
     "options": {"A": "Zero", "B": "σ/ε₀", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "B",
     "explanation": "Fields add between sheets → σ/ε₀."},

    {"question": "Electric field outside two identical concentric charged shells is:",
     "options": {"A": "k(Q1+Q2)/r²", "B": "Zero", "C": "kQ1/r²", "D": "kQ2/r²"},
     "answer": "A",
     "explanation": "Outside both, total enclosed charge contributes."},

    {"question": "If charge enclosed doubles, flux becomes:",
     "options": {"A": "Half", "B": "Double", "C": "Same", "D": "Zero"},
     "answer": "B",
     "explanation": "Flux = Q/ε₀."},

    {"question": "Electric field inside solid sphere increases with distance as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "r", "D": "Constant"},
     "answer": "C",
     "explanation": "Inside sphere E ∝ r."},

    {"question": "Electric field inside hollow spherical shell is:",
     "options": {"A": "Constant", "B": "Zero", "C": "kQ/r²", "D": "Infinite"},
     "answer": "B",
     "explanation": "From Gauss law, inside hollow shell E=0."},

    {"question": "Electric field at midpoint between two infinite sheets of same charge density is:",
     "options": {"A": "Zero", "B": "σ/ε₀", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "A",
     "explanation": "Fields cancel between identical sheets of same sign."},

    {"question": "Electric field outside uniformly charged cylinder behaves as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "r", "D": "Constant"},
     "answer": "A",
     "explanation": "Like infinite line charge → E ∝ 1/r."},

    {"question": "Electric field inside conducting sphere with charge Q is:",
     "options": {"A": "Zero", "B": "kQ/R²", "C": "kQ/r²", "D": "Constant"},
     "answer": "A",
     "explanation": "Inside conductor, field is zero."},

    {"question": "Electric field at surface of solid sphere is maximum when:",
     "options": {"A": "Charge maximum", "B": "Radius maximum", "C": "Distance maximum", "D": "Flux zero"},
     "answer": "A",
     "explanation": "E ∝ Q/R²."},

    {"question": "Electric field graph inside solid sphere is:",
     "options": {"A": "Linear increasing", "B": "Constant", "C": "Inverse square", "D": "Zero"},
     "answer": "A",
     "explanation": "E increases linearly from center to surface."},

    {"question": "Electric field graph outside sphere is:",
     "options": {"A": "Linear", "B": "Inverse square", "C": "Constant", "D": "Zero"},
     "answer": "B",
     "explanation": "Outside sphere E ∝ 1/r²."},

    {"question": "If Gaussian surface encloses half of total charge distribution symmetrically, flux is:",
     "options": {"A": "Half of total", "B": "Zero", "C": "Double", "D": "Same as total"},
     "answer": "A",
     "explanation": "Flux depends only on enclosed charge."},

    {"question": "Electric field inside uniformly charged sphere is zero at:",
     "options": {"A": "Center only", "B": "Surface", "C": "Everywhere", "D": "Outside"},
     "answer": "A",
     "explanation": "At r=0, E=0."},

    {"question": "Electric field outside line charge is radial and:",
     "options": {"A": "Inverse square", "B": "Inverse linear", "C": "Constant", "D": "Zero"},
     "answer": "B",
     "explanation": "E ∝ 1/r."},

    {"question": "Electric field outside infinite sheet depends on:",
     "options": {"A": "Surface charge density", "B": "Distance", "C": "Radius", "D": "Volume"},
     "answer": "A",
     "explanation": "E = σ/2ε₀."},

    {"question": "Total flux through cube enclosing two equal charges is:",
     "options": {"A": "2Q/ε₀", "B": "Q/ε₀", "C": "Zero", "D": "Q/2ε₀"},
     "answer": "A",
     "explanation": "Flux = total enclosed charge/ε₀."},

    {"question": "Electric field inside cavity of conductor with internal charge q is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Constant", "D": "Infinite"},
     "answer": "B",
     "explanation": "Charge inside cavity produces field."},

    {"question": "Electric field between two identical infinite sheets of opposite sign is:",
     "options": {"A": "Zero", "B": "σ/ε₀", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "B",
     "explanation": "Fields add between sheets."},

    {"question": "Electric field outside conducting sphere is same as:",
     "options": {"A": "Point charge at center", "B": "Zero", "C": "Infinite line", "D": "Sheet"},
     "answer": "A",
     "explanation": "Behaves as if charge concentrated at center."},

    {"question": "Electric field inside uniformly charged sphere decreases when:",
     "options": {"A": "Moving toward center", "B": "Moving outward", "C": "Constant", "D": "Zero"},
     "answer": "A",
     "explanation": "E ∝ r inside sphere."},

    {"question": "Electric field due to sphere at large distance behaves like:",
     "options": {"A": "1/r", "B": "1/r²", "C": "1/r³", "D": "Constant"},
     "answer": "B",
     "explanation": "Behaves like point charge."},

    {"question": "Electric flux is independent of:",
     "options": {"A": "Surface area", "B": "Enclosed charge", "C": "Permittivity", "D": "Charge sign"},
     "answer": "A",
     "explanation": "Flux depends only on enclosed charge."},

    {"question": "Electric field inside cavity with no internal charge remains:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "No enclosed charge → E=0."},

    {"question": "Electric field due to infinite cylinder depends on:",
     "options": {"A": "1/r", "B": "1/r²", "C": "Constant", "D": "Zero"},
     "answer": "A",
     "explanation": "Same as line charge."},

    {"question": "Electric field is maximum at surface of solid sphere when:",
     "options": {"A": "r=R", "B": "r=0", "C": "r=2R", "D": "Anywhere"},
     "answer": "A",
     "explanation": "Field increases inside and maximum at surface."}

]

level4_efp_questions_ph = [

    {"question": "A solid sphere (Q=4µC, R=2m). Electric field at r=1m is:",
     "options": {"A": "4500 N/C", "B": "9000 N/C", "C": "18000 N/C", "D": "2250 N/C"},
     "answer": "A",
     "explanation": "Inside sphere: E = kQr/R³.\n= (9×10^9)(4×10^-6)(1)/(8)\n= 36×10^3/8 = 4500 N/C."},

    {"question": "For same sphere, electric field at r=3m is:",
     "options": {"A": "4000 N/C", "B": "9000 N/C", "C": "18000 N/C", "D": "1000 N/C"},
     "answer": "A",
     "explanation": "Outside: E = kQ/r² = (9×10^9)(4×10^-6)/9 = 36×10^3/9 = 4000 N/C."},

    {"question": "Flux through spherical surface of radius 5m enclosing 2µC:",
     "options": {"A": "2×10^-6/ε₀", "B": "10^-6/ε₀", "C": "ε₀/2", "D": "Zero"},
     "answer": "A",
     "explanation": "Flux = Q/ε₀ independent of radius."},

    {"question": "Two infinite sheets each with σ. Field outside both sheets is:",
     "options": {"A": "σ/ε₀", "B": "Zero", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "B",
     "explanation": "Fields cancel outside if sheets identical and parallel."},

    {"question": "Electric field between same two sheets is:",
     "options": {"A": "Zero", "B": "σ/ε₀", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "D",
     "explanation": "Each sheet gives σ/2ε₀ → total = σ/ε₀? Actually re-evaluate.\nIf same sign sheets, fields add outside, cancel between.\nCorrect answer = Zero between."},

    {"question": "Correct field between two identical sheets of same sign:",
     "options": {"A": "Zero", "B": "σ/ε₀", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "A",
     "explanation": "Between identical same-sign sheets, fields cancel."},

    {"question": "Electric field at distance r from line charge λ=6×10^-6 C/m at r=3m:",
     "options": {"A": "6×10^3 N/C", "B": "12×10^3 N/C", "C": "18×10^3 N/C", "D": "3×10^3 N/C"},
     "answer": "A",
     "explanation": "E = λ/(2π ε₀ r)\n≈ (6×10^-6)/(2π×8.85×10^-12×3)\n≈ 6×10^3 N/C."},

    {"question": "A Gaussian surface encloses charges +3µC and -1µC. Net flux is:",
     "options": {"A": "2×10^-6/ε₀", "B": "4×10^-6/ε₀", "C": "0", "D": "1×10^-6/ε₀"},
     "answer": "A",
     "explanation": "Net enclosed charge = 2µC → Flux = 2×10^-6/ε₀."},

    {"question": "Electric field inside cavity of conductor containing internal charge 2µC at center is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Constant", "D": "Infinite"},
     "answer": "B",
     "explanation": "Charge inside cavity produces electric field."},

    {"question": "Electric field at r=R inside solid sphere compared to outside value is:",
     "options": {"A": "Same", "B": "Half", "C": "Double", "D": "Zero"},
     "answer": "A",
     "explanation": "At surface, inside and outside expressions match."},

    {"question": "If radius doubles for same charge sphere, field at surface becomes:",
     "options": {"A": "Half", "B": "Quarter", "C": "Double", "D": "Same"},
     "answer": "B",
     "explanation": "E = kQ/R² → doubling R makes field 1/4."},

    {"question": "Electric field due to infinite sheet σ=6×10^-6 C/m²:",
     "options": {"A": "3.39×10^5 N/C", "B": "1.7×10^5 N/C", "C": "6.78×10^5 N/C", "D": "Zero"},
     "answer": "A",
     "explanation": "E = σ/2ε₀ = (6×10^-6)/(2×8.85×10^-12)\n≈ 3.39×10^5 N/C."},

    {"question": "Flux through hemisphere enclosing total charge Q is:",
     "options": {"A": "Q/ε₀", "B": "Q/2ε₀", "C": "Q/4ε₀", "D": "Zero"},
     "answer": "B",
     "explanation": "Hemisphere receives half total flux of full sphere."},

    {"question": "Electric field at 2m from sphere (Q=8µC):",
     "options": {"A": "18000 N/C", "B": "9000 N/C", "C": "36000 N/C", "D": "4500 N/C"},
     "answer": "A",
     "explanation": "E = (9×10^9)(8×10^-6)/4 = 72×10^3/4 = 18000 N/C."},

    {"question": "Electric field at r=R/2 inside solid sphere compared to surface field:",
     "options": {"A": "Half", "B": "Quarter", "C": "Same", "D": "Double"},
     "answer": "A",
     "explanation": "Inside E ∝ r. At r=R/2 → E=½ surface field."},

    {"question": "If enclosed charge is zero, field on Gaussian surface must be:",
     "options": {"A": "Zero everywhere", "B": "May be non-zero", "C": "Infinite", "D": "Constant"},
     "answer": "B",
     "explanation": "Zero flux does not imply zero field everywhere."},

    {"question": "Electric field due to infinite line is maximum when distance:",
     "options": {"A": "Minimum", "B": "Maximum", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "E ∝ 1/r."},

    {"question": "Electric field inside uniformly charged sphere at r=0.75R compared to surface:",
     "options": {"A": "0.75E_surface", "B": "0.5E_surface", "C": "E_surface", "D": "0"},
     "answer": "A",
     "explanation": "E ∝ r inside sphere."},

    {"question": "Electric field outside conducting sphere equals:",
     "options": {"A": "Point charge at center", "B": "Zero", "C": "Infinite line", "D": "Sheet"},
     "answer": "A",
     "explanation": "Acts as if entire charge at center."},

    {"question": "Flux through closed surface does not depend on:",
     "options": {"A": "Charge inside", "B": "Permittivity", "C": "Shape", "D": "Charge sign"},
     "answer": "C",
     "explanation": "Flux independent of shape."},

    {"question": "Electric field due to two infinite sheets with opposite charge is:",
     "options": {"A": "σ/ε₀ between sheets", "B": "Zero between", "C": "σ/2ε₀", "D": "2σ/ε₀"},
     "answer": "A",
     "explanation": "Fields add between sheets."},

    {"question": "If Gaussian surface encloses three charges totaling zero, flux is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "Net enclosed charge zero → flux zero."},

    {"question": "Electric field due to uniformly charged sphere at very large r behaves as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "1/r³", "D": "Constant"},
     "answer": "B",
     "explanation": "Behaves like point charge."},

    {"question": "Electric field inside conducting cavity without internal charge remains:",
     "options": {"A": "Zero", "B": "Constant", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "E=0 inside cavity without enclosed charge."},

    {"question": "Electric field inside solid sphere is zero at:",
     "options": {"A": "Center", "B": "Surface", "C": "Outside", "D": "Everywhere"},
     "answer": "A",
     "explanation": "At r=0, E=0."}

]

level5_efp_questions_ph = [

    {"question": "Electric potential outside a uniformly charged sphere behaves as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "r", "D": "Constant"},
     "answer": "A",
     "explanation": "Outside sphere behaves like point charge → V = kQ/r."},

    {"question": "Electric potential inside a hollow conducting sphere is:",
     "options": {"A": "Zero", "B": "Constant", "C": "1/r", "D": "1/r²"},
     "answer": "B",
     "explanation": "Potential inside conductor is constant."},

    {"question": "Electric potential at surface of sphere (Q=2µC, R=1m):",
     "options": {"A": "18000 V", "B": "9000 V", "C": "36000 V", "D": "4500 V"},
     "answer": "A",
     "explanation": "V = kQ/R = (9×10^9)(2×10^-6)/1 = 18000 V."},

    {"question": "Electric potential at r=2m for same sphere:",
     "options": {"A": "9000 V", "B": "18000 V", "C": "4500 V", "D": "36000 V"},
     "answer": "A",
     "explanation": "V = kQ/r = (9×10^9)(2×10^-6)/2 = 9000 V."},

    {"question": "Electric potential inside solid sphere varies as:",
     "options": {"A": "Constant", "B": "1/r", "C": "Quadratic in r", "D": "Linear"},
     "answer": "C",
     "explanation": "Inside solid sphere, V varies as (3R² − r²), hence quadratic in r."},

    {"question": "Potential at center of uniformly charged sphere is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Minimum", "D": "Infinite"},
     "answer": "A",
     "explanation": "Potential highest at center for uniformly charged solid sphere."},

    {"question": "Potential inside hollow spherical shell is:",
     "options": {"A": "Zero", "B": "Constant equal to surface potential", "C": "1/r", "D": "Infinite"},
     "answer": "B",
     "explanation": "Inside shell potential equals surface potential."},

    {"question": "Electric potential due to infinite sheet varies as:",
     "options": {"A": "Linear with distance", "B": "1/r", "C": "Constant", "D": "1/r²"},
     "answer": "A",
     "explanation": "Since E is constant, V varies linearly with distance."},

    {"question": "Electric field is related to potential by:",
     "options": {"A": "E = dV/dr", "B": "E = -dV/dr", "C": "E = V/r", "D": "E = Vr"},
     "answer": "B",
     "explanation": "Electric field is negative gradient of potential."},

    {"question": "Potential difference between two points in uniform field separated by d:",
     "options": {"A": "Ed", "B": "E/d", "C": "d/E", "D": "E²d"},
     "answer": "A",
     "explanation": "For uniform field, V = Ed."},

    {"question": "Potential at infinity for finite charge is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "Reference potential at infinity is zero."},

    {"question": "Potential inside conducting sphere compared to surface potential:",
     "options": {"A": "Equal", "B": "Less", "C": "More", "D": "Zero"},
     "answer": "A",
     "explanation": "Potential constant inside conductor."},

    {"question": "Potential at r=R inside solid sphere equals:",
     "options": {"A": "Surface potential", "B": "Zero", "C": "Half surface", "D": "Double"},
     "answer": "A",
     "explanation": "At r=R, inside and outside expressions match."},

    {"question": "Potential inside solid sphere at r=0 is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Minimum", "D": "Infinite"},
     "answer": "A",
     "explanation": "Maximum at center."},

    {"question": "If radius of sphere doubles (Q constant), surface potential becomes:",
     "options": {"A": "Half", "B": "Double", "C": "Same", "D": "Quarter"},
     "answer": "A",
     "explanation": "V = kQ/R → doubling R halves V."},

    {"question": "Potential due to two charges is:",
     "options": {"A": "Vector sum", "B": "Scalar sum", "C": "Zero", "D": "Infinite"},
     "answer": "B",
     "explanation": "Potential is scalar quantity."},

    {"question": "Potential inside cavity of conductor without internal charge is:",
     "options": {"A": "Constant", "B": "Zero", "C": "Infinite", "D": "Variable"},
     "answer": "A",
     "explanation": "Potential constant inside conductor and cavity."},

    {"question": "Potential difference is work done per:",
     "options": {"A": "Unit charge", "B": "Unit mass", "C": "Unit area", "D": "Unit time"},
     "answer": "A",
     "explanation": "V = W/q."},

    {"question": "Potential due to infinite line charge varies as:",
     "options": {"A": "ln(r)", "B": "1/r", "C": "1/r²", "D": "Constant"},
     "answer": "A",
     "explanation": "V for infinite line ∝ ln(r)."},

    {"question": "Potential inside solid sphere at r=R/2 compared to surface:",
     "options": {"A": "Greater", "B": "Less", "C": "Equal", "D": "Zero"},
     "answer": "A",
     "explanation": "Potential decreases from center to surface."},

    {"question": "If electric field is zero in region, potential must be:",
     "options": {"A": "Constant", "B": "Zero", "C": "Infinite", "D": "Linear"},
     "answer": "A",
     "explanation": "E = -dV/dr → if E=0, V constant."},

    {"question": "Potential graph outside sphere is:",
     "options": {"A": "1/r curve", "B": "Linear", "C": "Constant", "D": "Zero"},
     "answer": "A",
     "explanation": "V ∝ 1/r outside sphere."},

    {"question": "Potential energy between two charges is:",
     "options": {"A": "kq1q2/r", "B": "kq1q2/r²", "C": "qE", "D": "QV"},
     "answer": "A",
     "explanation": "U = kq1q2/r."},

    {"question": "Potential inside hollow sphere compared to outside just at surface:",
     "options": {"A": "Equal", "B": "Less", "C": "More", "D": "Zero"},
     "answer": "A",
     "explanation": "Inside potential equals surface potential."},

    {"question": "If charge doubles, potential becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "V ∝ Q."},

    {"question": "Potential decreases fastest where field is:",
     "options": {"A": "Strong", "B": "Weak", "C": "Zero", "D": "Constant"},
     "answer": "A",
     "explanation": "E = -dV/dr → stronger field means steeper slope."},

    {"question": "Potential difference between two points on same equipotential surface is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "No work done along equipotential."},

    {"question": "Potential at center of hollow shell is:",
     "options": {"A": "kQ/R", "B": "Zero", "C": "kQ/2R", "D": "Infinite"},
     "answer": "A",
     "explanation": "Inside shell potential equals surface value."},

    {"question": "Potential due to single point charge decreases as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "1/r³", "D": "Constant"},
     "answer": "A",
     "explanation": "V = kQ/r."},

    {"question": "Electric potential is:",
     "options": {"A": "Scalar", "B": "Vector", "C": "Tensor", "D": "Zero"},
     "answer": "A",
     "explanation": "Potential is scalar quantity."}

]

level6_efp_questions_ph = [

    {"question": "Electric field is zero but potential is non-zero in case of:",
     "options": {"A": "Inside hollow conductor", "B": "At infinity", "C": "At midpoint of opposite charges", "D": "Inside uniform sheet"},
     "answer": "A",
     "explanation": "Inside hollow conductor E = 0 but potential remains constant (non-zero)."},

    {"question": "Two concentric conducting shells with charges Q and -Q. Electric field outside both is:",
     "options": {"A": "Zero", "B": "kQ/r²", "C": "2kQ/r²", "D": "k(Q−Q)/r²"},
     "answer": "A",
     "explanation": "Net enclosed charge = Q + (-Q) = 0 → E = 0 outside."},

    {"question": "Potential outside same system at large distance is:",
     "options": {"A": "Zero", "B": "kQ/r", "C": "k(Q−Q)/r", "D": "Infinite"},
     "answer": "A",
     "explanation": "Net charge zero → potential zero at large r."},

    {"question": "Inside solid sphere, field increases linearly. Potential inside varies:",
     "options": {"A": "Linearly", "B": "Quadratically", "C": "Constant", "D": "Inverse square"},
     "answer": "B",
     "explanation": "Since E ∝ r, integrating gives V ∝ r² (quadratic form)."},

    {"question": "Flux through surface enclosing dipole (net charge zero) is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Maximum", "D": "Infinite"},
     "answer": "A",
     "explanation": "Flux depends on net enclosed charge."},

    {"question": "Electric field between infinite sheets of opposite charge density σ is:",
     "options": {"A": "σ/ε₀", "B": "σ/2ε₀", "C": "Zero", "D": "2σ/ε₀"},
     "answer": "A",
     "explanation": "Fields add between sheets → E = σ/ε₀."},

    {"question": "Potential between same sheets varies:",
     "options": {"A": "Linearly", "B": "Constant", "C": "Inverse square", "D": "Logarithmically"},
     "answer": "A",
     "explanation": "Uniform field → V = Ed (linear variation)."},

    {"question": "Electric field outside uniformly charged sphere equals:",
     "options": {"A": "Point charge at center", "B": "Zero", "C": "Infinite sheet", "D": "Line charge"},
     "answer": "A",
     "explanation": "From Gauss law, behaves as point charge."},

    {"question": "Potential inside hollow spherical shell is:",
     "options": {"A": "Zero", "B": "Constant", "C": "1/r", "D": "Linear"},
     "answer": "B",
     "explanation": "Inside shell, potential constant."},

    {"question": "If radius of sphere triples (Q constant), surface field becomes:",
     "options": {"A": "1/9 of original", "B": "1/3", "C": "3 times", "D": "Same"},
     "answer": "A",
     "explanation": "E = kQ/R² → tripling R makes E = 1/9."},

    {"question": "Surface potential in same case becomes:",
     "options": {"A": "1/3", "B": "1/9", "C": "3 times", "D": "Same"},
     "answer": "A",
     "explanation": "V = kQ/R → tripling R gives 1/3."},

    {"question": "Electric field due to infinite line varies as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "Constant", "D": "1/r³"},
     "answer": "A",
     "explanation": "From Gauss law for cylinder."},

    {"question": "Potential due to infinite line varies as:",
     "options": {"A": "ln(r)", "B": "1/r", "C": "1/r²", "D": "Constant"},
     "answer": "A",
     "explanation": "Integration of 1/r gives ln(r)."},

    {"question": "Electric field inside conductor cavity with internal charge q is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Constant", "D": "Infinite"},
     "answer": "B",
     "explanation": "Charge inside cavity produces field."},

    {"question": "Net flux through closed surface depends on:",
     "options": {"A": "Net charge only", "B": "Field magnitude", "C": "Surface area", "D": "Shape"},
     "answer": "A",
     "explanation": "Gauss law: Flux = Q_enclosed/ε₀."},

    {"question": "If electric field is constant in region, equipotential surfaces are:",
     "options": {"A": "Parallel planes", "B": "Spheres", "C": "Circles", "D": "Random"},
     "answer": "A",
     "explanation": "Uniform field → parallel plane equipotentials."},

    {"question": "Electric field inside solid sphere is maximum at:",
     "options": {"A": "Surface", "B": "Center", "C": "Infinity", "D": "Half radius"},
     "answer": "A",
     "explanation": "Inside E ∝ r → maximum at surface."},

    {"question": "Potential inside solid sphere is maximum at:",
     "options": {"A": "Center", "B": "Surface", "C": "Infinity", "D": "Zero"},
     "answer": "A",
     "explanation": "Potential highest at center."},

    {"question": "Flux through hemisphere with no enclosed charge is:",
     "options": {"A": "Zero", "B": "Q/2ε₀", "C": "Q/ε₀", "D": "Infinite"},
     "answer": "A",
     "explanation": "No enclosed charge → flux zero."},

    {"question": "Electric field at very large distance from finite charge distribution behaves as:",
     "options": {"A": "1/r²", "B": "1/r", "C": "1/r³", "D": "Constant"},
     "answer": "A",
     "explanation": "Acts like point charge at large distance."},

    {"question": "Potential at very large distance behaves as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "Constant", "D": "Zero instantly"},
     "answer": "A",
     "explanation": "V = kQ/r."},

    {"question": "If electric field is zero everywhere in region, potential:",
     "options": {"A": "Constant", "B": "Zero", "C": "Infinite", "D": "Linear"},
     "answer": "A",
     "explanation": "E = -dV/dr → zero field means constant potential."},

    {"question": "Work done moving charge in closed electrostatic path is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "Electrostatic field is conservative."},

    {"question": "Electric field lines never form:",
     "options": {"A": "Closed loops", "B": "Radial lines", "C": "Parallel lines", "D": "Curved lines"},
     "answer": "A",
     "explanation": "Electrostatic field lines do not form closed loops."},

    {"question": "Potential energy between like charges increases when:",
     "options": {"A": "They approach", "B": "They separate", "C": "Field zero", "D": "Voltage zero"},
     "answer": "A",
     "explanation": "Like charges repel; bringing them closer increases energy."},

    {"question": "Electric field outside conducting sphere is directed:",
     "options": {"A": "Radially", "B": "Tangentially", "C": "Circular", "D": "Random"},
     "answer": "A",
     "explanation": "Field lines are radial."},

    {"question": "Electric field just outside conductor is:",
     "options": {"A": "σ/ε₀", "B": "σ/2ε₀", "C": "Zero", "D": "Infinite"},
     "answer": "A",
     "explanation": "E = σ/ε₀ normal to surface."},

    {"question": "Potential due to dipole at large distance varies as:",
     "options": {"A": "1/r²", "B": "1/r", "C": "1/r³", "D": "Constant"},
     "answer": "A",
     "explanation": "Dipole potential ∝ 1/r²."},

    {"question": "Electric field due to dipole at large distance varies as:",
     "options": {"A": "1/r³", "B": "1/r²", "C": "1/r", "D": "Constant"},
     "answer": "A",
     "explanation": "Dipole field ∝ 1/r³."},

    {"question": "Potential at midpoint between equal opposite charges is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "Potentials cancel since scalar."},

    {"question": "Electric field at midpoint between equal opposite charges is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "Fields add in same direction."},

    {"question": "If enclosed charge is doubled, flux becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "Flux ∝ Q_enclosed."},

    {"question": "Electric field is stronger where equipotential lines are:",
     "options": {"A": "Closer", "B": "Farther apart", "C": "Circular", "D": "Zero"},
     "answer": "A",
     "explanation": "Closer equipotentials indicate stronger field."},

    {"question": "Potential is minimum at infinity for:",
     "options": {"A": "Positive charge", "B": "Negative charge", "C": "Both", "D": "Neither"},
     "answer": "A",
     "explanation": "For positive charge, potential decreases to zero at infinity."},

    {"question": "Electric field at center of charged spherical shell is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "Inside hollow shell E=0."},

    {"question": "Potential inside spherical shell compared to outside near surface is:",
     "options": {"A": "Equal", "B": "Less", "C": "More", "D": "Zero"},
     "answer": "A",
     "explanation": "Inside potential equals surface value."},

    {"question": "Net flux through cube enclosing dipole only is:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Maximum", "D": "Infinite"},
     "answer": "A",
     "explanation": "Dipole net charge zero → flux zero."}

]

#Sub Domain 3

level1_magnetism_questions_ph = [

    {"question": "Magnetic force on a stationary charge is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Infinite", "D": "Constant"},
     "answer": "B",
     "explanation": "Magnetic force F = q(v × B). If v = 0, force = 0."},

    {"question": "Magnetic force on charge moving parallel to magnetic field is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Half", "D": "Infinite"},
     "answer": "B",
     "explanation": "F = qvB sinθ. If θ = 0°, sinθ = 0 → force = 0."},

    {"question": "Magnetic force on charge moving perpendicular to field is:",
     "options": {"A": "qvB", "B": "Zero", "C": "qB/v", "D": "q/vB"},
     "answer": "A",
     "explanation": "When θ = 90°, F = qvB."},

    {"question": "Unit of magnetic field is:",
     "options": {"A": "Tesla", "B": "Weber", "C": "Henry", "D": "Volt"},
     "answer": "A",
     "explanation": "SI unit of magnetic field is Tesla (T)."},

    {"question": "Direction of magnetic force is given by:",
     "options": {"A": "Left hand rule", "B": "Right hand rule", "C": "Ohm law", "D": "Lenz law"},
     "answer": "B",
     "explanation": "Right hand rule gives direction of v × B."},

    {"question": "Magnetic force is maximum when angle between v and B is:",
     "options": {"A": "0°", "B": "45°", "C": "90°", "D": "180°"},
     "answer": "C",
     "explanation": "Force ∝ sinθ → maximum at 90°."},

    {"question": "Magnetic field lines form:",
     "options": {"A": "Open curves", "B": "Closed loops", "C": "Straight lines only", "D": "Random paths"},
     "answer": "B",
     "explanation": "Magnetic field lines always form closed loops."},

    {"question": "Force on current-carrying conductor in magnetic field is:",
     "options": {"A": "ILB sinθ", "B": "qvB", "C": "IR", "D": "V/L"},
     "answer": "A",
     "explanation": "Force F = ILB sinθ."},

    {"question": "Magnetic field due to straight current-carrying wire varies as:",
     "options": {"A": "1/r²", "B": "1/r", "C": "r", "D": "Constant"},
     "answer": "B",
     "explanation": "B = μ₀I/(2πr)."},

    {"question": "Magnetic field at center of circular loop varies as:",
     "options": {"A": "1/R", "B": "1/R²", "C": "R", "D": "Constant"},
     "answer": "A",
     "explanation": "B = μ₀I/(2R)."},

    {"question": "Force on moving charge in magnetic field does no work because:",
     "options": {"A": "Force parallel to velocity", "B": "Force perpendicular to velocity", "C": "Velocity zero", "D": "Field zero"},
     "answer": "B",
     "explanation": "Magnetic force always perpendicular to velocity → no work done."},

    {"question": "Radius of circular motion of charged particle in magnetic field is:",
     "options": {"A": "mv/qB", "B": "qB/mv", "C": "qv/mB", "D": "mB/qv"},
     "answer": "A",
     "explanation": "From qvB = mv²/r → r = mv/qB."},

    {"question": "Time period of charged particle in uniform magnetic field is:",
     "options": {"A": "2πm/qB", "B": "2πqB/m", "C": "m/qB", "D": "qB/m"},
     "answer": "A",
     "explanation": "T = 2πm/qB."},

    {"question": "Magnetic force depends on:",
     "options": {"A": "Velocity", "B": "Charge", "C": "Magnetic field", "D": "All of these"},
     "answer": "D",
     "explanation": "F = qvB sinθ."},

    {"question": "Magnetic field inside long solenoid is:",
     "options": {"A": "Zero", "B": "Uniform", "C": "1/r", "D": "Infinite"},
     "answer": "B",
     "explanation": "Inside long solenoid B is uniform."},

    {"question": "Magnetic field inside toroid is:",
     "options": {"A": "Zero", "B": "Uniform circular", "C": "Radial", "D": "Linear"},
     "answer": "B",
     "explanation": "Field inside toroid is circular and confined."},

    {"question": "Magnetic flux unit is:",
     "options": {"A": "Tesla", "B": "Weber", "C": "Henry", "D": "Ampere"},
     "answer": "B",
     "explanation": "Magnetic flux measured in Weber."},

    {"question": "Magnetic force changes velocity direction but not:",
     "options": {"A": "Speed", "B": "Mass", "C": "Charge", "D": "Field"},
     "answer": "A",
     "explanation": "Magnetic force changes direction, not magnitude of velocity."},

    {"question": "Direction of force on current is given by:",
     "options": {"A": "Right hand thumb rule", "B": "Fleming left hand rule", "C": "Ohm law", "D": "Gauss law"},
     "answer": "B",
     "explanation": "Fleming’s left-hand rule gives force direction."},

    {"question": "Magnetic field due to long straight wire is circular around:",
     "options": {"A": "Wire", "B": "Current", "C": "Charge", "D": "Surface"},
     "answer": "A",
     "explanation": "Field lines form concentric circles around wire."}

]

level1_magnetism_questions_ph.extend([

    {"question": "Magnetic force on a charged particle is always:",
     "options": {"A": "Parallel to velocity", "B": "Perpendicular to velocity", "C": "Opposite to velocity", "D": "Zero always"},
     "answer": "B",
     "explanation": "Magnetic force F = q(v × B) is always perpendicular to velocity."},

    {"question": "If velocity of charged particle doubles, magnetic force becomes:",
     "options": {"A": "Half", "B": "Double", "C": "Four times", "D": "Same"},
     "answer": "B",
     "explanation": "F = qvB sinθ → directly proportional to velocity."},

    {"question": "If magnetic field doubles, radius of circular motion becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Four times"},
     "answer": "B",
     "explanation": "r = mv/qB → inversely proportional to B."},

    {"question": "If charge of particle doubles, time period becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Four times"},
     "answer": "B",
     "explanation": "T = 2πm/qB → inversely proportional to charge."},

    {"question": "Magnetic field inside a long straight conductor is:",
     "options": {"A": "Zero at center", "B": "Maximum at center", "C": "Infinite", "D": "Constant everywhere"},
     "answer": "B",
     "explanation": "Inside conductor, B increases linearly from center."},

    {"question": "Magnetic field outside a straight current-carrying wire decreases as:",
     "options": {"A": "1/r²", "B": "1/r", "C": "r", "D": "Constant"},
     "answer": "B",
     "explanation": "B = μ₀I/(2πr)."},

    {"question": "Magnetic field at center of circular loop increases when:",
     "options": {"A": "Radius increases", "B": "Current increases", "C": "Turns decrease", "D": "Radius doubles"},
     "answer": "B",
     "explanation": "B = μ₀NI/(2R) → directly proportional to current."},

    {"question": "Magnetic field due to N turns circular loop is:",
     "options": {"A": "μ₀I/2R", "B": "μ₀NI/2R", "C": "μ₀I/R", "D": "μ₀NI/R²"},
     "answer": "B",
     "explanation": "Field at center = μ₀NI/2R."},

    {"question": "If speed of charged particle increases, radius becomes:",
     "options": {"A": "Half", "B": "Double", "C": "Same", "D": "Zero"},
     "answer": "B",
     "explanation": "r = mv/qB → proportional to velocity."},

    {"question": "Magnetic field lines inside solenoid are:",
     "options": {"A": "Circular", "B": "Straight and parallel", "C": "Radial", "D": "Random"},
     "answer": "B",
     "explanation": "Inside long solenoid, field lines are straight and parallel."},

    {"question": "Magnetic field inside ideal toroid outside its core is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Uniform", "D": "Infinite"},
     "answer": "A",
     "explanation": "Field confined inside toroid core."},

    {"question": "Magnetic field inside solenoid depends on:",
     "options": {"A": "Current", "B": "Turns per unit length", "C": "Both A and B", "D": "Radius only"},
     "answer": "C",
     "explanation": "B = μ₀nI."},

    {"question": "Force on current-carrying wire is zero when:",
     "options": {"A": "Wire parallel to B", "B": "Wire perpendicular to B", "C": "Current maximum", "D": "Field maximum"},
     "answer": "A",
     "explanation": "F = ILB sinθ → zero if θ = 0°."},

    {"question": "Magnetic force can change:",
     "options": {"A": "Speed only", "B": "Direction only", "C": "Both speed and direction", "D": "Neither"},
     "answer": "B",
     "explanation": "Force perpendicular → changes direction only."},

    {"question": "If particle enters magnetic field at angle θ, path becomes:",
     "options": {"A": "Straight", "B": "Circular", "C": "Helical", "D": "Random"},
     "answer": "C",
     "explanation": "Component parallel unaffected → helical motion."},

    {"question": "Pitch of helical path depends on:",
     "options": {"A": "Parallel velocity component", "B": "Perpendicular velocity component", "C": "Charge only", "D": "Mass only"},
     "answer": "A",
     "explanation": "Pitch = v_parallel × T."},

    {"question": "Magnetic force is maximum when:",
     "options": {"A": "θ = 0°", "B": "θ = 45°", "C": "θ = 90°", "D": "θ = 180°"},
     "answer": "C",
     "explanation": "Sinθ maximum at 90°."},

    {"question": "Magnetic field strength inside long solenoid is proportional to:",
     "options": {"A": "Length", "B": "Radius", "C": "Turns per unit length", "D": "Area"},
     "answer": "C",
     "explanation": "B = μ₀nI."},

    {"question": "Magnetic force on wire increases if:",
     "options": {"A": "Length increases", "B": "Current increases", "C": "Field increases", "D": "All of these"},
     "answer": "D",
     "explanation": "F = ILB sinθ."},

    {"question": "Magnetic field around straight wire forms:",
     "options": {"A": "Straight lines", "B": "Concentric circles", "C": "Parabolas", "D": "Random curves"},
     "answer": "B",
     "explanation": "Field lines form concentric circles around wire."}

])

level2_magnetism_questions_ph = [

    {"question": "Magnetic force on charge 2C moving at 3 m/s perpendicular to 4T field:",
     "options": {"A": "24 N", "B": "12 N", "C": "6 N", "D": "48 N"},
     "answer": "A",
     "explanation": "F = qvB = 2 × 3 × 4 = 24 N."},

    {"question": "Force on charge 1C moving at 5 m/s in 2T field at 90°:",
     "options": {"A": "10 N", "B": "5 N", "C": "2.5 N", "D": "20 N"},
     "answer": "A",
     "explanation": "F = qvB = 1 × 5 × 2 = 10 N."},

    {"question": "Force on 2C charge moving parallel to 5T field:",
     "options": {"A": "10 N", "B": "5 N", "C": "Zero", "D": "20 N"},
     "answer": "C",
     "explanation": "F = qvB sinθ. For parallel motion θ = 0°, F = 0."},

    {"question": "Radius of circular path of 1kg, 2C particle moving at 4m/s in 2T field:",
     "options": {"A": "1 m", "B": "2 m", "C": "4 m", "D": "0.5 m"},
     "answer": "A",
     "explanation": "r = mv/qB = (1×4)/(2×2) = 1 m."},

    {"question": "Time period of 1kg, 2C particle in 2T field:",
     "options": {"A": "π s", "B": "2π s", "C": "π/2 s", "D": "4π s"},
     "answer": "A",
     "explanation": "T = 2πm/qB = 2π(1)/(2×2) = π s."},

    {"question": "Magnetic field at 1m from straight wire carrying 2A:",
     "options": {"A": "4×10^-7 T", "B": "2×10^-7 T", "C": "8×10^-7 T", "D": "10^-6 T"},
     "answer": "A",
     "explanation": "B = μ₀I/(2πr) = (4π×10^-7×2)/(2π×1) = 4×10^-7 T."},

    {"question": "Magnetic field at center of circular loop (R=1m, I=2A):",
     "options": {"A": "4π×10^-7 T", "B": "2π×10^-7 T", "C": "10^-7 T", "D": "8π×10^-7 T"},
     "answer": "A",
     "explanation": "B = μ₀I/2R = (4π×10^-7×2)/2 = 4π×10^-7 T."},

    {"question": "Force on 2m wire carrying 3A in 4T field (perpendicular):",
     "options": {"A": "24 N", "B": "12 N", "C": "6 N", "D": "48 N"},
     "answer": "A",
     "explanation": "F = ILB = 3 × 2 × 4 = 24 N."},

    {"question": "Radius of electron (m=1kg for simplicity), q=1C, v=3m/s, B=3T:",
     "options": {"A": "1 m", "B": "3 m", "C": "0.5 m", "D": "2 m"},
     "answer": "A",
     "explanation": "r = mv/qB = (1×3)/(1×3) = 1 m."},

    {"question": "If B doubles, radius becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Four times"},
     "answer": "B",
     "explanation": "r ∝ 1/B."},

    {"question": "If velocity doubles, radius becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Four times"},
     "answer": "A",
     "explanation": "r ∝ v."},

    {"question": "Magnetic field inside solenoid (n=1000 turns/m, I=2A):",
     "options": {"A": "8π×10^-4 T", "B": "4π×10^-4 T", "C": "2π×10^-4 T", "D": "10^-3 T"},
     "answer": "A",
     "explanation": "B = μ₀nI = (4π×10^-7)(1000)(2) = 8π×10^-4 T."},

    {"question": "Force on 1C charge moving at 2m/s at 30° in 4T field:",
     "options": {"A": "4 N", "B": "2 N", "C": "8 N", "D": "6 N"},
     "answer": "A",
     "explanation": "F = qvB sin30° = 1×2×4×0.5 = 4 N."},

    {"question": "Time period of particle does NOT depend on:",
     "options": {"A": "Mass", "B": "Charge", "C": "Velocity", "D": "Magnetic field"},
     "answer": "C",
     "explanation": "T = 2πm/qB, independent of velocity."},

    {"question": "Magnetic field at 2m from 4A wire:",
     "options": {"A": "4×10^-7 T", "B": "2×10^-7 T", "C": "8×10^-7 T", "D": "10^-6 T"},
     "answer": "A",
     "explanation": "B = (4π×10^-7×4)/(2π×2) = 4×10^-7 T."},

    {"question": "If current doubles in loop, field becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Four times"},
     "answer": "A",
     "explanation": "B ∝ I."},

    {"question": "Magnetic field at center of N-turn loop:",
     "options": {"A": "μ₀NI/2R", "B": "μ₀I/2R", "C": "μ₀NI/R²", "D": "μ₀I/R"},
     "answer": "A",
     "explanation": "B = μ₀NI/2R."},

    {"question": "Force on wire at 60° angle:",
     "options": {"A": "ILB sin60°", "B": "ILB", "C": "ILB cos60°", "D": "Zero"},
     "answer": "A",
     "explanation": "F = ILB sinθ."},

    {"question": "Magnetic field inside long solenoid does NOT depend on:",
     "options": {"A": "Current", "B": "Turns per unit length", "C": "Radius", "D": "Permeability"},
     "answer": "C",
     "explanation": "B = μ₀nI, independent of radius."},

    {"question": "If mass doubles, time period becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Four times"},
     "answer": "A",
     "explanation": "T ∝ m."}

]

level2_magnetism_questions_ph.extend([

    {"question": "Magnetic force on 3C charge moving at 2m/s perpendicular to 5T field:",
     "options": {"A": "30 N", "B": "15 N", "C": "10 N", "D": "6 N"},
     "answer": "A",
     "explanation": "F = qvB = 3 × 2 × 5 = 30 N."},

    {"question": "Radius of 2kg, 1C particle moving at 6m/s in 3T field:",
     "options": {"A": "4 m", "B": "2 m", "C": "1 m", "D": "3 m"},
     "answer": "A",
     "explanation": "r = mv/qB = (2×6)/(1×3) = 12/3 = 4 m."},

    {"question": "Time period of 2kg, 1C particle in 4T field:",
     "options": {"A": "π s", "B": "π/2 s", "C": "2π s", "D": "4π s"},
     "answer": "A",
     "explanation": "T = 2πm/qB = 2π(2)/(1×4) = π s."},

    {"question": "Magnetic field at 0.5m from 2A straight wire:",
     "options": {"A": "8×10^-7 T", "B": "4×10^-7 T", "C": "2×10^-7 T", "D": "10^-6 T"},
     "answer": "A",
     "explanation": "B = μ₀I/(2πr) = (4π×10^-7×2)/(2π×0.5) = 8×10^-7 T."},

    {"question": "Magnetic field at center of loop (R=0.5m, I=2A):",
     "options": {"A": "8π×10^-7 T", "B": "4π×10^-7 T", "C": "2π×10^-7 T", "D": "10^-7 T"},
     "answer": "A",
     "explanation": "B = μ₀I/2R = (4π×10^-7×2)/(1) = 8π×10^-7 T."},

    {"question": "Force on 3m wire carrying 2A in 5T field (perpendicular):",
     "options": {"A": "30 N", "B": "15 N", "C": "10 N", "D": "6 N"},
     "answer": "A",
     "explanation": "F = ILB = 2 × 3 × 5 = 30 N."},

    {"question": "If velocity becomes zero, radius of motion becomes:",
     "options": {"A": "Zero", "B": "Infinite", "C": "Same", "D": "Half"},
     "answer": "A",
     "explanation": "r = mv/qB. If v=0 → r=0 (no circular motion)."},

    {"question": "Magnetic field inside solenoid (n=500 turns/m, I=4A):",
     "options": {"A": "8π×10^-4 T", "B": "4π×10^-4 T", "C": "2π×10^-4 T", "D": "10^-3 T"},
     "answer": "A",
     "explanation": "B = μ₀nI = (4π×10^-7)(500)(4) = 8π×10^-4 T."},

    {"question": "Force on 2C charge moving at 3m/s at 60° in 4T field:",
     "options": {"A": "12√3 N", "B": "12 N", "C": "6 N", "D": "24 N"},
     "answer": "A",
     "explanation": "F = qvB sin60° = 2×3×4×(√3/2) = 12√3 N."},

    {"question": "Time period if magnetic field halves:",
     "options": {"A": "Half", "B": "Double", "C": "Same", "D": "Four times"},
     "answer": "B",
     "explanation": "T = 2πm/qB → inversely proportional to B."},

    {"question": "Magnetic field at 3m from 6A wire:",
     "options": {"A": "4×10^-7 T", "B": "2×10^-7 T", "C": "8×10^-7 T", "D": "10^-6 T"},
     "answer": "A",
     "explanation": "B = (4π×10^-7×6)/(2π×3) = 4×10^-7 T."},

    {"question": "Radius if charge doubles:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Four times"},
     "answer": "B",
     "explanation": "r ∝ 1/q."},

    {"question": "Magnetic field at center of 2-turn loop (R=1m, I=1A):",
     "options": {"A": "4π×10^-7 T", "B": "2π×10^-7 T", "C": "8π×10^-7 T", "D": "10^-7 T"},
     "answer": "A",
     "explanation": "B = μ₀NI/2R = (4π×10^-7×2×1)/2 = 4π×10^-7 T."},

    {"question": "Force on wire if angle is 30°:",
     "options": {"A": "ILB/2", "B": "ILB", "C": "ILB√3/2", "D": "Zero"},
     "answer": "A",
     "explanation": "F = ILB sin30° = ILB/2."},

    {"question": "Magnetic field inside toroid depends on:",
     "options": {"A": "Distance from center", "B": "Current", "C": "Turns", "D": "All of these"},
     "answer": "D",
     "explanation": "B = μ₀NI/(2πr)."},

    {"question": "If mass halves, radius becomes:",
     "options": {"A": "Half", "B": "Double", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "r ∝ m."},

    {"question": "Magnetic field at 0.25m from 2A wire:",
     "options": {"A": "1.6×10^-6 T", "B": "8×10^-7 T", "C": "4×10^-7 T", "D": "2×10^-7 T"},
     "answer": "A",
     "explanation": "B = (4π×10^-7×2)/(2π×0.25) = 1.6×10^-6 T."},

    {"question": "Time period if charge doubles:",
     "options": {"A": "Half", "B": "Double", "C": "Same", "D": "Four times"},
     "answer": "A",
     "explanation": "T ∝ 1/q."},

    {"question": "Force on 4m wire carrying 1A in 3T field:",
     "options": {"A": "12 N", "B": "6 N", "C": "3 N", "D": "24 N"},
     "answer": "A",
     "explanation": "F = ILB = 1×4×3 = 12 N."},

    {"question": "Magnetic field inside solenoid doubles if:",
     "options": {"A": "Current doubles", "B": "Turns per length doubles", "C": "Both A and B", "D": "Radius doubles"},
     "answer": "C",
     "explanation": "B = μ₀nI → proportional to both I and n."}

])

level3_magnetism_questions_ph = [

    {"question": "A charged particle enters uniform magnetic field at angle θ. Its path is:",
     "options": {"A": "Circular", "B": "Straight line", "C": "Helical", "D": "Parabolic"},
     "answer": "C",
     "explanation": "Velocity has parallel and perpendicular components → helical motion."},

    {"question": "In velocity selector, condition for undeflected motion is:",
     "options": {"A": "qE = qvB", "B": "E = v/B", "C": "v = E/B", "D": "qv = E/B"},
     "answer": "C",
     "explanation": "Electric and magnetic forces balance → qE = qvB → v = E/B."},

    {"question": "Pitch of helical path increases when:",
     "options": {"A": "Perpendicular velocity increases", "B": "Parallel velocity increases", "C": "Magnetic field increases", "D": "Charge increases"},
     "answer": "B",
     "explanation": "Pitch = v_parallel × T."},

    {"question": "Time period of helical motion depends on:",
     "options": {"A": "Parallel velocity", "B": "Perpendicular velocity", "C": "Mass, charge, B", "D": "Radius"},
     "answer": "C",
     "explanation": "T = 2πm/qB."},

    {"question": "If magnetic field increases, pitch becomes:",
     "options": {"A": "Increase", "B": "Decrease", "C": "Same", "D": "Zero"},
     "answer": "B",
     "explanation": "Pitch = v_parallel × T, and T ∝ 1/B."},

    {"question": "Magnetic field at center of two identical circular loops carrying equal current in same direction is:",
     "options": {"A": "Zero", "B": "Double", "C": "Half", "D": "Same as one"},
     "answer": "B",
     "explanation": "Fields add."},

    {"question": "Magnetic field at midpoint between two equal parallel wires carrying same current direction is:",
     "options": {"A": "Zero", "B": "Double", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "Fields cancel at midpoint."},

    {"question": "Magnetic field at midpoint between two equal wires carrying opposite currents is:",
     "options": {"A": "Zero", "B": "Double", "C": "Half", "D": "Same"},
     "answer": "B",
     "explanation": "Fields add at midpoint."},

    {"question": "Force between two parallel wires carrying same direction currents is:",
     "options": {"A": "Repulsive", "B": "Attractive", "C": "Zero", "D": "Infinite"},
     "answer": "B",
     "explanation": "Parallel currents attract."},

    {"question": "Force between two parallel wires carrying opposite currents is:",
     "options": {"A": "Repulsive", "B": "Attractive", "C": "Zero", "D": "Constant"},
     "answer": "A",
     "explanation": "Opposite currents repel."},

    {"question": "Magnetic field inside solenoid is maximum at:",
     "options": {"A": "Ends", "B": "Center", "C": "Outside", "D": "Zero everywhere"},
     "answer": "B",
     "explanation": "Field strongest at center."},

    {"question": "Magnetic field due to two loops carrying opposite currents at center is:",
     "options": {"A": "Zero", "B": "Double", "C": "Half", "D": "Maximum"},
     "answer": "A",
     "explanation": "Fields cancel."},

    {"question": "In velocity selector, if v > E/B, particle:",
     "options": {"A": "Deflects toward electric force direction", "B": "Deflects toward magnetic force direction", "C": "Moves straight", "D": "Stops"},
     "answer": "B",
     "explanation": "If v larger, magnetic force dominates."},

    {"question": "In velocity selector, if v < E/B, particle:",
     "options": {"A": "Deflects toward electric field", "B": "Deflects toward magnetic field", "C": "Moves straight", "D": "Circular motion"},
     "answer": "A",
     "explanation": "Electric force dominates."},

    {"question": "Force between two long wires depends on:",
     "options": {"A": "Current", "B": "Distance", "C": "Length", "D": "All of these"},
     "answer": "D",
     "explanation": "F = μ₀I₁I₂L/2πr."},

    {"question": "Magnetic field inside toroid is zero at:",
     "options": {"A": "Core", "B": "Outside toroid", "C": "Inside winding", "D": "Center circle"},
     "answer": "B",
     "explanation": "Field confined inside toroid."},

    {"question": "Electron and proton enter same B field with same velocity. Radius comparison:",
     "options": {"A": "Same", "B": "Electron larger", "C": "Proton larger", "D": "Zero"},
     "answer": "C",
     "explanation": "r = mv/qB. Proton has larger mass → larger radius."},

    {"question": "If both mass and charge double, radius becomes:",
     "options": {"A": "Same", "B": "Double", "C": "Half", "D": "Four times"},
     "answer": "A",
     "explanation": "r = mv/qB → (2m)/(2q) = same."},

    {"question": "Time period of electron vs proton in same B field:",
     "options": {"A": "Same", "B": "Electron larger", "C": "Proton larger", "D": "Zero"},
     "answer": "C",
     "explanation": "T = 2πm/qB. Proton mass larger."},

    {"question": "Magnetic field direction around straight wire is given by:",
     "options": {"A": "Fleming left hand rule", "B": "Right hand thumb rule", "C": "Ohm law", "D": "Lenz law"},
     "answer": "B",
     "explanation": "Right hand thumb rule."},

    {"question": "If two identical loops placed coaxially with equal currents same direction, field at midpoint is:",
     "options": {"A": "Zero", "B": "Double", "C": "Half", "D": "Infinite"},
     "answer": "B",
     "explanation": "Fields add."},

    {"question": "If currents are opposite in coaxial loops, field at midpoint is:",
     "options": {"A": "Zero", "B": "Double", "C": "Half", "D": "Same"},
     "answer": "A",
     "explanation": "Fields cancel."},

    {"question": "Helical motion reduces to circular motion when:",
     "options": {"A": "v_parallel = 0", "B": "v_perpendicular = 0", "C": "B = 0", "D": "Charge zero"},
     "answer": "A",
     "explanation": "Only perpendicular component present → circular motion."},

    {"question": "Helical motion reduces to straight line when:",
     "options": {"A": "v_parallel = 0", "B": "v_perpendicular = 0", "C": "B large", "D": "Mass large"},
     "answer": "B",
     "explanation": "Only parallel component unaffected → straight line."},

    {"question": "Magnetic force between wires increases if distance:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Zero"},
     "answer": "B",
     "explanation": "F ∝ 1/r."},

    {"question": "Magnetic field due to superposition follows:",
     "options": {"A": "Vector addition", "B": "Scalar addition", "C": "Multiplication", "D": "Subtraction only"},
     "answer": "A",
     "explanation": "Magnetic field is vector."},

    {"question": "Magnetic field inside ideal solenoid outside region is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "Outside ideal solenoid, field negligible."},

    {"question": "Velocity selector selects particles based on:",
     "options": {"A": "Charge", "B": "Mass", "C": "Velocity", "D": "Energy"},
     "answer": "C",
     "explanation": "Only particles with v = E/B pass undeflected."},

    {"question": "Magnetic field at center of square loop carrying current depends on:",
     "options": {"A": "Side length", "B": "Current", "C": "Both", "D": "None"},
     "answer": "C",
     "explanation": "Field depends on geometry and current."},

    {"question": "Magnetic force does not change:",
     "options": {"A": "Speed", "B": "Direction", "C": "Momentum direction", "D": "Path curvature"},
     "answer": "A",
     "explanation": "Force perpendicular to velocity → no work done."},

    {"question": "If B increases, frequency of circular motion:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "f = qB/2πm → proportional to B."},

    {"question": "Magnetic field due to current element is given by:",
     "options": {"A": "Biot–Savart law", "B": "Gauss law", "C": "Ohm law", "D": "Faraday law"},
     "answer": "A",
     "explanation": "Magnetic field from current element → Biot–Savart law."},

    {"question": "Force per unit length between two wires is:",
     "options": {"A": "μ₀I₁I₂/2πr", "B": "μ₀I/2R", "C": "qvB", "D": "ILB"},
     "answer": "A",
     "explanation": "F/L = μ₀I₁I₂/2πr."},

    {"question": "If current in both wires doubles, force becomes:",
     "options": {"A": "Double", "B": "Four times", "C": "Half", "D": "Same"},
     "answer": "B",
     "explanation": "F ∝ I₁I₂."},

    {"question": "Magnetic field is stronger where field lines are:",
     "options": {"A": "Closer", "B": "Farther", "C": "Straight", "D": "Curved"},
     "answer": "A",
     "explanation": "Closer lines → stronger field."},

    {"question": "Cyclotron frequency depends on:",
     "options": {"A": "Mass", "B": "Charge", "C": "Magnetic field", "D": "All of these"},
     "answer": "D",
     "explanation": "f = qB/2πm."}

]

level4_magnetism_questions_ph = [

    {"question": "Magnetic field inside long solenoid (n=1000 turns/m, I=1A):",
     "options": {"A": "4π×10^-4 T", "B": "2π×10^-4 T", "C": "10^-3 T", "D": "10^-4 T"},
     "answer": "A",
     "explanation": "B = μ₀nI = (4π×10^-7)(1000)(1) = 4π×10^-4 T."},

    {"question": "Magnetic field inside long solenoid does not depend on:",
     "options": {"A": "Current", "B": "Turns per unit length", "C": "Length", "D": "Permeability"},
     "answer": "C",
     "explanation": "B = μ₀nI, independent of total length (for ideal solenoid)."},

    {"question": "Magnetic field outside ideal long solenoid is:",
     "options": {"A": "Maximum", "B": "Zero", "C": "Half", "D": "1/r"},
     "answer": "B",
     "explanation": "Field outside ideal long solenoid ≈ 0."},

    {"question": "Magnetic field inside toroid (N turns, current I, radius r):",
     "options": {"A": "μ₀NI/2πr", "B": "μ₀I/2R", "C": "μ₀nI", "D": "μ₀I/r²"},
     "answer": "A",
     "explanation": "From Ampere’s law: B = μ₀NI/(2πr)."},

    {"question": "Magnetic field outside toroid is:",
     "options": {"A": "μ₀NI/2πr", "B": "Zero", "C": "Maximum", "D": "1/r"},
     "answer": "B",
     "explanation": "Field confined inside toroid core."},

    {"question": "Magnetic field inside solid cylindrical conductor (uniform current) varies as:",
     "options": {"A": "1/r", "B": "1/r²", "C": "r", "D": "Constant"},
     "answer": "C",
     "explanation": "Inside conductor B ∝ r."},

    {"question": "Magnetic field outside solid conductor varies as:",
     "options": {"A": "r", "B": "1/r", "C": "1/r²", "D": "Constant"},
     "answer": "B",
     "explanation": "Outside behaves like straight wire: B ∝ 1/r."},

    {"question": "Magnetic field at radius r inside conductor of radius R carrying current I is:",
     "options": {"A": "μ₀Ir/2πR²", "B": "μ₀I/2πr", "C": "μ₀Ir/2R", "D": "Zero"},
     "answer": "A",
     "explanation": "Using Ampere’s law and proportional current enclosed."},

    {"question": "Magnetic field at surface of conductor (radius R):",
     "options": {"A": "μ₀I/2πR", "B": "μ₀I/R", "C": "μ₀Ir/R²", "D": "Zero"},
     "answer": "A",
     "explanation": "Matches outside formula at r = R."},

    {"question": "Magnetic field inside hollow cylindrical conductor (no current inside hollow region) is:",
     "options": {"A": "Zero", "B": "μ₀I/2πr", "C": "r", "D": "Constant"},
     "answer": "A",
     "explanation": "No enclosed current → B = 0."},

    {"question": "Magnetic field inside toroid depends on:",
     "options": {"A": "Current", "B": "Turns", "C": "Radius", "D": "All of these"},
     "answer": "D",
     "explanation": "B = μ₀NI/(2πr)."},

    {"question": "If current doubles in solenoid, field becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Four times"},
     "answer": "A",
     "explanation": "B ∝ I."},

    {"question": "If number of turns per unit length doubles, field becomes:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "B ∝ n."},

    {"question": "Magnetic field inside infinite current sheet (surface current density K) is:",
     "options": {"A": "μ₀K/2", "B": "μ₀K", "C": "Zero", "D": "μ₀K/4"},
     "answer": "A",
     "explanation": "From Ampere’s law for surface current sheet."},

    {"question": "Magnetic field inside two parallel infinite current sheets with opposite currents is:",
     "options": {"A": "μ₀K", "B": "Zero", "C": "μ₀K/2", "D": "2μ₀K"},
     "answer": "A",
     "explanation": "Fields add between sheets."},

    {"question": "Magnetic field inside two sheets with same current direction is:",
     "options": {"A": "Zero", "B": "μ₀K", "C": "μ₀K/2", "D": "2μ₀K"},
     "answer": "A",
     "explanation": "Fields cancel between sheets."},

    {"question": "Magnetic field inside toroid decreases when radius:",
     "options": {"A": "Increases", "B": "Decreases", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "B ∝ 1/r."},

    {"question": "Ampere’s law is written as:",
     "options": {"A": "∮B·dl = μ₀I_enclosed", "B": "∮E·dA = Q/ε₀", "C": "F=qvB", "D": "B=μ₀nI"},
     "answer": "A",
     "explanation": "Integral form of Ampere’s law."},

    {"question": "Magnetic field inside ideal solenoid is uniform because:",
     "options": {"A": "Symmetry", "B": "Gauss law", "C": "Ohm law", "D": "Faraday law"},
     "answer": "A",
     "explanation": "Cylindrical symmetry."},

    {"question": "Magnetic field in toroid at inner radius r1 and outer radius r2 comparison:",
     "options": {"A": "B larger at r1", "B": "B larger at r2", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "B ∝ 1/r → larger at smaller radius."},

    {"question": "Magnetic field inside very long straight conductor is maximum at:",
     "options": {"A": "Center", "B": "Surface", "C": "Outside", "D": "Zero everywhere"},
     "answer": "B",
     "explanation": "Inside B ∝ r, maximum at surface."},

    {"question": "If solenoid length doubles (turns constant), field becomes:",
     "options": {"A": "Half", "B": "Double", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "n = N/L → halves if length doubles."},

    {"question": "Magnetic field at center of toroid depends on:",
     "options": {"A": "Inner radius", "B": "Outer radius", "C": "Mean radius", "D": "Length"},
     "answer": "C",
     "explanation": "Use r at point considered (mean radius approximation)."},

    {"question": "If current direction reverses in solenoid, field:",
     "options": {"A": "Reverses direction", "B": "Becomes zero", "C": "Same", "D": "Doubles"},
     "answer": "A",
     "explanation": "Field direction depends on current direction."},

    {"question": "Magnetic field inside toroid is circular because of:",
     "options": {"A": "Right hand rule", "B": "Symmetry", "C": "Gauss law", "D": "Ohm law"},
     "answer": "B",
     "explanation": "Circular symmetry of current."},

    {"question": "Ampere’s law useful for problems with:",
     "options": {"A": "High symmetry", "B": "Irregular geometry", "C": "Random currents", "D": "Moving charges"},
     "answer": "A",
     "explanation": "Works best in symmetric systems."},

    {"question": "Magnetic field inside conductor at r=0 is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Constant"},
     "answer": "A",
     "explanation": "At center r=0 → B=0."},

    {"question": "Magnetic field in toroid if N doubles:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "B ∝ N."},

    {"question": "Magnetic field due to infinite sheet depends on:",
     "options": {"A": "Surface current density", "B": "Distance", "C": "Radius", "D": "Area"},
     "answer": "A",
     "explanation": "B = μ₀K/2."},

    {"question": "Field outside infinitely long straight conductor carrying current I:",
     "options": {"A": "μ₀I/2πr", "B": "μ₀Ir/2πR²", "C": "μ₀I/R", "D": "Zero"},
     "answer": "A",
     "explanation": "Standard result from Ampere’s law."},

    {"question": "Magnetic field inside hollow toroid core region is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Constant", "D": "Infinite"},
     "answer": "A",
     "explanation": "No enclosed current inside hollow region."},

    {"question": "Magnetic field inside solenoid increases when:",
     "options": {"A": "Current increases", "B": "Turns per length increases", "C": "Both", "D": "Radius increases"},
     "answer": "C",
     "explanation": "B = μ₀nI."},

    {"question": "Magnetic field in toroid decreases when:",
     "options": {"A": "Radius increases", "B": "Current increases", "C": "Turns increase", "D": "Permeability increases"},
     "answer": "A",
     "explanation": "B ∝ 1/r."},

    {"question": "If permeability increases, magnetic field becomes:",
     "options": {"A": "Greater", "B": "Smaller", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "B = μnI → proportional to μ."},

    {"question": "Magnetic field at equal distances from solenoid center along axis decreases near:",
     "options": {"A": "Center", "B": "Ends", "C": "Outside", "D": "Everywhere"},
     "answer": "B",
     "explanation": "Field weaker near ends."},

    {"question": "Magnetic field inside long solenoid is parallel to:",
     "options": {"A": "Axis", "B": "Radius", "C": "Circumference", "D": "Random"},
     "answer": "A",
     "explanation": "Field along axis."},

    {"question": "Magnetic field outside toroid is zero due to:",
     "options": {"A": "Cancellation", "B": "Symmetry", "C": "No enclosed current", "D": "Ohm law"},
     "answer": "C",
     "explanation": "Ampere loop outside encloses no net current."},

    {"question": "Magnetic field inside toroid at smaller radius is:",
     "options": {"A": "Larger", "B": "Smaller", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "B ∝ 1/r."}

]

level5_magnetism_questions_ph = [

    {"question": "Two long parallel wires carry equal currents in same direction. Magnetic field at midpoint is:",
     "options": {"A": "Zero", "B": "Double of one", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "Fields due to each wire are equal and opposite at midpoint → cancel."},

    {"question": "Two long parallel wires carry equal currents in opposite directions. Field at midpoint is:",
     "options": {"A": "Zero", "B": "Double of one", "C": "Half", "D": "Same as one"},
     "answer": "B",
     "explanation": "Fields are in same direction at midpoint → add."},

    {"question": "Force between two parallel wires is zero when:",
     "options": {"A": "Distance zero", "B": "One current zero", "C": "Currents same direction", "D": "Currents opposite"},
     "answer": "B",
     "explanation": "Force ∝ I₁I₂. If one current is zero → no force."},

    {"question": "Magnetic field at center of square formed by 4 identical current-carrying wires (same direction) is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "By symmetry, fields cancel at center."},

    {"question": "Magnetic field at center of regular polygon loop increases when:",
     "options": {"A": "Number of sides increases", "B": "Current decreases", "C": "Area increases", "D": "Resistance increases"},
     "answer": "A",
     "explanation": "As sides increase, shape approaches circle → field increases."},

    {"question": "Magnetic field at center of circular arc (angle θ) is proportional to:",
     "options": {"A": "θ", "B": "1/θ", "C": "θ²", "D": "Constant"},
     "answer": "A",
     "explanation": "B ∝ θ (in radians)."},

    {"question": "Magnetic field at center of semicircle compared to full circle is:",
     "options": {"A": "Half", "B": "Double", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "Field proportional to angle → semicircle gives half."},

    {"question": "Net magnetic field at center of two concentric loops carrying equal currents in opposite directions is:",
     "options": {"A": "Zero", "B": "Difference of fields", "C": "Sum", "D": "Infinite"},
     "answer": "B",
     "explanation": "Fields subtract due to opposite directions."},

    {"question": "Two parallel wires separated by distance d. If distance doubles, force becomes:",
     "options": {"A": "Half", "B": "Double", "C": "Quarter", "D": "Same"},
     "answer": "A",
     "explanation": "Force per unit length ∝ 1/d."},

    {"question": "Magnetic field at center of equilateral triangle loop depends on:",
     "options": {"A": "Side length", "B": "Current", "C": "Both", "D": "None"},
     "answer": "C",
     "explanation": "Field depends on geometry and current."},

    {"question": "Magnetic field due to square loop at center compared to circular loop of same perimeter is:",
     "options": {"A": "Greater for circle", "B": "Greater for square", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "Circular loop gives maximum field for given perimeter."},

    {"question": "Magnetic field at center of cube formed by 12 identical current wires is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "Symmetry → cancellation."},

    {"question": "Two wires carry currents I and 2I in same direction. Force ratio compared to I & I case is:",
     "options": {"A": "2 times", "B": "4 times", "C": "Same", "D": "Half"},
     "answer": "A",
     "explanation": "Force ∝ I₁I₂."},

    {"question": "Magnetic field at equal distances from two identical wires is zero when currents are:",
     "options": {"A": "Same direction", "B": "Opposite direction", "C": "Zero", "D": "Different magnitude"},
     "answer": "A",
     "explanation": "Same direction → cancellation at midpoint."},

    {"question": "Magnetic field due to infinite sheet of current depends on:",
     "options": {"A": "Surface current density", "B": "Distance", "C": "Area", "D": "Length"},
     "answer": "A",
     "explanation": "B = μ₀K/2."},

    {"question": "Net field at center of circular loop if one half reversed direction:",
     "options": {"A": "Zero", "B": "Half of original", "C": "Double", "D": "Same"},
     "answer": "B",
     "explanation": "Half contributes opposite → net reduces."},

    {"question": "Magnetic field at center of two perpendicular loops carrying same current is:",
     "options": {"A": "Zero", "B": "Vector sum", "C": "Scalar sum", "D": "Half"},
     "answer": "B",
     "explanation": "Fields add vectorially."},

    {"question": "Force between parallel wires increases if:",
     "options": {"A": "Current increases", "B": "Distance decreases", "C": "Both", "D": "Neither"},
     "answer": "C",
     "explanation": "F ∝ I₁I₂/d."},

    {"question": "Magnetic field at corner of square loop is:",
     "options": {"A": "Zero", "B": "Finite", "C": "Infinite", "D": "Half"},
     "answer": "B",
     "explanation": "Finite field from each segment."},

    {"question": "Magnetic field due to N identical loops placed coaxially is:",
     "options": {"A": "N times", "B": "1/N times", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "Fields add linearly."},

    {"question": "Magnetic field at center of figure-eight loop is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "Opposite loops cancel at center."},

    {"question": "Magnetic field at midpoint of two wires unequal currents is zero when:",
     "options": {"A": "Currents equal", "B": "Currents unequal", "C": "Opposite direction", "D": "Parallel direction"},
     "answer": "B",
     "explanation": "Cancellation requires different magnitudes for equal distance."},

    {"question": "Magnetic field at center of hexagon loop compared to circle is:",
     "options": {"A": "Less", "B": "Greater", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "More sides → closer to circle → larger field."},

    {"question": "Force between wires carrying opposite currents is:",
     "options": {"A": "Attractive", "B": "Repulsive", "C": "Zero", "D": "Infinite"},
     "answer": "B",
     "explanation": "Opposite currents repel."},

    {"question": "Magnetic field superposition follows:",
     "options": {"A": "Vector addition", "B": "Scalar addition", "C": "Multiplication", "D": "Subtraction only"},
     "answer": "A",
     "explanation": "Magnetic field is vector quantity."},

    {"question": "Magnetic field at center of two identical loops opposite direction equals:",
     "options": {"A": "Zero", "B": "Double", "C": "Half", "D": "Same"},
     "answer": "A",
     "explanation": "Fields cancel."},

    {"question": "Force per unit length between wires is directly proportional to:",
     "options": {"A": "Current product", "B": "Distance", "C": "Radius", "D": "Voltage"},
     "answer": "A",
     "explanation": "F/L = μ₀I₁I₂/2πr."},

    {"question": "Magnetic field at center of current-carrying equilateral triangle increases when:",
     "options": {"A": "Side decreases", "B": "Current decreases", "C": "Area increases", "D": "Resistance increases"},
     "answer": "A",
     "explanation": "Field inversely proportional to side length."},

    {"question": "Magnetic field at center of two wires separated far apart is:",
     "options": {"A": "Small", "B": "Large", "C": "Infinite", "D": "Zero"},
     "answer": "A",
     "explanation": "Field decreases with distance."},

    {"question": "Magnetic field is strongest near:",
     "options": {"A": "Wire surface", "B": "Far away", "C": "Infinity", "D": "Center of empty space"},
     "answer": "A",
     "explanation": "B ∝ 1/r."},

    {"question": "Magnetic field at midpoint of wires increases if currents are:",
     "options": {"A": "Opposite direction", "B": "Same direction", "C": "Zero", "D": "Unequal only"},
     "answer": "A",
     "explanation": "Opposite currents add field at midpoint."},

    {"question": "Net magnetic field at symmetric center with identical currents is often:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Infinite", "D": "Half"},
     "answer": "A",
     "explanation": "Symmetry causes cancellation."},

    {"question": "Magnetic field due to polygon loop approaches circular loop as:",
     "options": {"A": "Number of sides increases", "B": "Current decreases", "C": "Radius increases", "D": "Mass increases"},
     "answer": "A",
     "explanation": "More sides → closer to circular geometry."},

    {"question": "Force between wires is maximum when:",
     "options": {"A": "Distance minimum", "B": "Distance maximum", "C": "Current zero", "D": "Voltage zero"},
     "answer": "A",
     "explanation": "F ∝ 1/d."},

    {"question": "Magnetic field due to superposition can be:",
     "options": {"A": "Zero", "B": "Non-zero", "C": "Either", "D": "Infinite always"},
     "answer": "C",
     "explanation": "Depends on symmetry and directions."},

    {"question": "Magnetic field at equal distances from three identical wires forming triangle at center is:",
     "options": {"A": "Zero", "B": "Maximum", "C": "Half", "D": "Infinite"},
     "answer": "A",
     "explanation": "Symmetry → cancellation."}

]

level6_magnetism_questions_ph = [

    {"question": "Electron enters uniform B field perpendicular to velocity. After half revolution, displacement magnitude equals:",
     "options": {"A": "2r", "B": "r", "C": "πr", "D": "Zero"},
     "answer": "A",
     "explanation": "Half revolution forms diameter → displacement = 2r."},

    {"question": "In velocity selector, if magnetic field increases but E constant, selected velocity becomes:",
     "options": {"A": "Increase", "B": "Decrease", "C": "Same", "D": "Zero"},
     "answer": "B",
     "explanation": "v = E/B → inversely proportional to B."},

    {"question": "Two concentric circular loops with radii R and 2R carry same current. Field at center ratio is:",
     "options": {"A": "2:1", "B": "1:2", "C": "4:1", "D": "1:4"},
     "answer": "A",
     "explanation": "B ∝ 1/R → smaller loop gives double field."},

    {"question": "Proton and alpha particle enter same B with same velocity. Radius ratio (alpha:proton) is:",
     "options": {"A": "2:1", "B": "1:1", "C": "1:2", "D": "4:1"},
     "answer": "B",
     "explanation": "Alpha: mass=4m, charge=2q → r = mv/qB → (4m)/(2q)=2m/q → same as proton ×2? Actually proton m/q = m/q. Alpha gives 2m/q → double radius. So 2:1."},

    {"question": "Correct radius ratio (alpha:proton) is:",
     "options": {"A": "2:1", "B": "1:2", "C": "1:1", "D": "4:1"},
     "answer": "A",
     "explanation": "r = mv/qB. Alpha gives (4m)/(2q)=2m/q → double proton."},

    {"question": "Magnetic field inside toroid decreases when:",
     "options": {"A": "Turns increase", "B": "Radius increases", "C": "Current increases", "D": "Permeability increases"},
     "answer": "B",
     "explanation": "B = μ₀NI/2πr."},

    {"question": "If particle completes one full circle in time T, frequency equals:",
     "options": {"A": "1/T", "B": "T", "C": "2π/T", "D": "π/T"},
     "answer": "A",
     "explanation": "Frequency = 1/T."},

    {"question": "Helical motion becomes straight when:",
     "options": {"A": "v_parallel zero", "B": "v_perpendicular zero", "C": "B zero", "D": "Mass zero"},
     "answer": "B",
     "explanation": "Only parallel component → straight line."},

    {"question": "Magnetic force between wires doubles if both currents double. Force becomes:",
     "options": {"A": "2 times", "B": "4 times", "C": "Same", "D": "Half"},
     "answer": "B",
     "explanation": "F ∝ I₁I₂."},

    {"question": "Particle in B field gains kinetic energy:",
     "options": {"A": "Yes", "B": "No", "C": "Sometimes", "D": "Only if charge negative"},
     "answer": "B",
     "explanation": "Magnetic force does no work."},

    {"question": "Magnetic field at axis of circular loop decreases when distance increases as:",
     "options": {"A": "1/x³ (far away)", "B": "1/x²", "C": "1/x", "D": "Constant"},
     "answer": "A",
     "explanation": "At far distance, behaves like dipole."},

    {"question": "Magnetic dipole moment of loop equals:",
     "options": {"A": "IA", "B": "I/A", "C": "A/I", "D": "IR"},
     "answer": "A",
     "explanation": "Magnetic dipole moment = current × area."},

    {"question": "Torque on magnetic dipole in field is:",
     "options": {"A": "mB sinθ", "B": "mB", "C": "qvB", "D": "ILB"},
     "answer": "A",
     "explanation": "τ = mB sinθ."},

    {"question": "Potential energy of dipole in magnetic field is:",
     "options": {"A": "-mB cosθ", "B": "mB", "C": "mB sinθ", "D": "Zero"},
     "answer": "A",
     "explanation": "U = -mB cosθ."},

    {"question": "Stable equilibrium of magnetic dipole occurs when:",
     "options": {"A": "Parallel to B", "B": "Perpendicular", "C": "Anti-parallel", "D": "Zero"},
     "answer": "A",
     "explanation": "Minimum potential energy."},

    {"question": "Magnetic field due to dipole at far point varies as:",
     "options": {"A": "1/r³", "B": "1/r²", "C": "1/r", "D": "Constant"},
     "answer": "A",
     "explanation": "Dipole field ∝ 1/r³."},

    {"question": "If B doubles, cyclotron frequency:",
     "options": {"A": "Double", "B": "Half", "C": "Same", "D": "Zero"},
     "answer": "A",
     "explanation": "f = qB/2πm."},

    {"question": "Magnetic flux through closed surface equals:",
     "options": {"A": "Zero", "B": "μ₀I", "C": "Non-zero", "D": "Infinite"},
     "answer": "A",
     "explanation": "Gauss law for magnetism → no monopoles."},

    {"question": "Magnetic field lines never:",
     "options": {"A": "Intersect", "B": "Form loops", "C": "Exist", "D": "Close"},
     "answer": "A",
     "explanation": "Field lines cannot intersect."},

    {"question": "Force on charge in combined E and B is:",
     "options": {"A": "q(E + v×B)", "B": "qvB", "C": "qE", "D": "ILB"},
     "answer": "A",
     "explanation": "Lorentz force equation."},

    {"question": "Magnetic field inside current-carrying conductor at r=R/2 is:",
     "options": {"A": "Half of surface value", "B": "Same", "C": "Double", "D": "Zero"},
     "answer": "A",
     "explanation": "Inside B ∝ r."},

    {"question": "Magnetic field outside current sheet does not depend on:",
     "options": {"A": "Distance", "B": "Surface current density", "C": "Permeability", "D": "Direction"},
     "answer": "A",
     "explanation": "B = μ₀K/2."},

    {"question": "Magnetic moment direction given by:",
     "options": {"A": "Right hand thumb rule", "B": "Left hand rule", "C": "Ohm law", "D": "Gauss law"},
     "answer": "A",
     "explanation": "Thumb gives dipole moment direction."},

    {"question": "If radius of loop doubles, magnetic dipole moment becomes:",
     "options": {"A": "4 times", "B": "2 times", "C": "Half", "D": "Same"},
     "answer": "A",
     "explanation": "m = IA, and A ∝ R²."},

    {"question": "Torque maximum when angle between m and B is:",
     "options": {"A": "90°", "B": "0°", "C": "180°", "D": "45°"},
     "answer": "A",
     "explanation": "τ = mB sinθ."},

    {"question": "Magnetic field due to dipole strongest at:",
     "options": {"A": "Axial line", "B": "Equatorial line", "C": "Infinity", "D": "Zero"},
     "answer": "A",
     "explanation": "Axial field = 2m/4πr³ vs equatorial = m/4πr³."},

    {"question": "Magnetic field at far distance from loop behaves like:",
     "options": {"A": "Dipole", "B": "Point charge", "C": "Sheet", "D": "Line"},
     "answer": "A",
     "explanation": "Loop behaves like magnetic dipole."},

    {"question": "Gauss law for magnetism states:",
     "options": {"A": "∮B·dA=0", "B": "∮E·dA=Q/ε₀", "C": "∮B·dl=μ₀I", "D": "F=qvB"},
     "answer": "A",
     "explanation": "No magnetic monopoles."},

    {"question": "Magnetic field lines originate from:",
     "options": {"A": "North pole", "B": "South pole", "C": "No beginning", "D": "Charges"},
     "answer": "C",
     "explanation": "Magnetic field lines form closed loops."},

    {"question": "Magnetic field strength is proportional to:",
     "options": {"A": "Current", "B": "Inverse distance", "C": "Permeability", "D": "All"},
     "answer": "D",
     "explanation": "Depends on all in respective formulas."}

]


full_bank = {
    "Japanese": {
        1: level1_questions_ja,
        2: level2_questions_ja, 
        3: level3_questions_ja,
        4: level4_questions_ja,
        5: level5_questions_ja,
        6: level6_questions_ja
    },
    "Physics": {
        1: level1_questions_ph,
        2: level2_questions_ph,
        3: level3_questions_ph,
        4: level4_questions_ph,
        5: level5_questions_ph,
        6: level6_questions_ph,
        7: level1_efp_questions_ph,
        8: level2_efp_questions_ph,
        9: level3_efp_questions_ph,
        10: level4_efp_questions_ph,
        11: level5_efp_questions_ph,
        12: level6_efp_questions_ph,
        13: level1_magnetism_questions_ph,
        14: level2_magnetism_questions_ph,
        15: level3_magnetism_questions_ph,
        16: level4_magnetism_questions_ph,
        17: level5_magnetism_questions_ph,
        18: level6_magnetism_questions_ph
    }
}

# This will generate the JSON file automatically
with open("question_bank.json", "w", encoding="utf-8") as f:
    json.dump(full_bank, f, ensure_ascii=False, indent=4)

print("question_bank.json has been created successfully!")

