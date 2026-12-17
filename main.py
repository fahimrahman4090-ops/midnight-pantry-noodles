"""Writes the entry text to /output/entry.txt (make.fun gate format)."""
import os

ENTRY = 'MIDNIGHT PANTRY RESCUE: CRISPY CHILLI-GARLIC NOODLES (serves 1, 8 minutes)\nYou need: 80g dry instant noodles, 2 tbsp neutral oil, 3 garlic cloves finely sliced, 1 tsp chilli flakes, 1 tbsp soy sauce, 1 tsp sugar, 1 tsp vinegar, 2 tbsp hot noodle water, 1 spring onion sliced (or 1 tsp dried onion).\n1. Boil noodles 2 minutes, just shy of done. Save a mug of the water, drain.\n2. Cold pan: oil + garlic, medium heat 90 seconds until pale gold, never brown.\n3. Off the heat, stir in chilli flakes 10 seconds so they bloom, not burn.\n4. Add soy, sugar, vinegar and 2 tbsp noodle water; it should sizzle and gloss.\n5. Noodles in, toss 45 seconds on high heat until every strand shines and edges crisp slightly.\n6. Spring onion on top. Eat straight from the pan, standing up, like you meant it.\nPro tip: the 2 tbsp of starchy noodle water is the sauce — skip it and the oil pools; add it and it clings.'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
print(ENTRY)
