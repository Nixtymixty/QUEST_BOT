TOKEN = "instert ur token ig.."
PREFIX = "!"
CHECK_INTERVAL = 60


DIFFICULTY_ORDER = ["Easy", "Normal", "Hard", "Nightmare"]


DIFFICULTY_SETTINGS = {
"Easy": {"quest_min": 1, "quest_max": 2, "hours": 8, "penalty_add": 1},
"Normal": {"quest_min": 2, "quest_max": 3, "hours": 6, "penalty_add": 2},
"Hard": {"quest_min": 3, "quest_max": 5, "hours": 4, "penalty_add": 3},
"Nightmare": {"quest_min": 5, "quest_max": 7, "hours": 2, "penalty_add": 5},
} #untuk mengatur menit quest, jam, dan penalti


QUEST_POOL = [
"Drink 500ml water",
"Read 10 pages of a book",
"Clean your desk for 5 minutes",
"Do 15 push-ups",
"Meditate 5 minutes",
"Write a 100-word journal entry",
"Organize a folder",
"Study 25 minutes",
"Take a 10-minute walk",
"Tidy your bed",
]