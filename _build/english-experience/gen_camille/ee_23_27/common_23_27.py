# Shared helpers for Camille Lessons 23-27 (Stage 2, "tell what happened"): write a lesson file from the Lesson 17 template.
import json, html, os

REPO = '/home/claude/kingcretot.github.io'
TEMPLATE = os.path.join(REPO, 'camille', 'Camille_Lesson17_FeelingsAndEmotions.html')
TIERS = [[0, "🌟", "Star"], [15, "🥉", "Bronze"], [25, "🥈", "Silver"], [35, "🥇", "Gold"]]
HOW_FIRST = ["⭐ Every full sentence = a star!", "Chaque phrase complète = une étoile !"]
HOW_LAST = ["🏅 Collect stars for a medal", "Collectionne les étoiles pour une médaille"]
VOCAB_SUB = ("Tap a card to flip it. Say the word, then read the sentence!",
             "Touche une carte pour la retourner. Dis le mot, puis lis la phrase !")
WHEEL_SUB = ("Spin, read the question, and answer in a full sentence.",
             "Fais tourner la roue, lis la question et réponds avec une phrase complète.")
WHEEL_SUB2 = ("Spin, read the question, and answer with two sentences.",
              "Fais tourner la roue, lis la question et réponds avec deux phrases.")
BUILDER_SUB = ("Tap the words in the right order. Then say the sentence out loud!",
               "Touche les mots dans le bon ordre. Puis dis la phrase à voix haute !")
MEMORY_SUB = ("Find the picture and the word that go together. Say the word when you find a pair!",
              "Trouve l'image et le mot qui vont ensemble. Dis le mot quand tu trouves une paire !")
CHAT_SUB = ("Tap a question to see answer starters.", "Touche une question pour voir des débuts de réponse.")
TOS_SUB = ("Is it TRUE or SILLY?", "C'est VRAI ou C'est RIGOLO (faux) ?")
MCQ_SUB = ("Read the story. Pick the best answer.", "Lis l'histoire. Choisis la meilleure réponse.")


def write_lesson(n, title, filename, slides):
    L = {"brand": "Camille • Lesson %d" % n, "student": "Camille Carreau",
         "lesson": "Lesson %d — %s" % (n, title), "slides": slides}
    src = open(TEMPLATE, encoding='utf-8').read().split('\n')
    out, t_done, l_done = [], 0, 0
    for line in src:
        if line.startswith('<title>'):
            line = '<title>Camille • Lesson %d — %s</title>' % (n, html.escape(title, quote=False)); t_done += 1
        elif line.startswith('const L = '):
            line = 'const L = ' + json.dumps(L, ensure_ascii=False) + ';'; l_done += 1
        out.append(line)
    assert t_done == 1 and l_done == 1, (t_done, l_done)
    path = os.path.join(REPO, 'camille', filename)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    print('wrote', path)
