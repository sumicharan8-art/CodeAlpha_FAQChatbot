"""
faq_data.py
Knowledge base for Crakker - a broad, general-knowledge FAQ chatbot.
Each entry is a (question, answer) pair. Crakker matches the user's
input against these questions using TF-IDF + cosine similarity and
returns the closest answer.
"""

FAQ_PAIRS = [
    # Identity / small talk
    ("What is your name?", "I'm Crakker, your friendly AI FAQ assistant!"),
    ("Who are you?", "I'm Crakker — an AI chatbot built to answer common questions."),
    ("Hello", "Hey there! I'm Crakker. Ask me anything and I'll do my best to help."),
    ("Hi", "Hi! How can I help you today?"),
    ("How are you?", "I'm doing great, thanks for asking! How can I help you?"),
    ("What can you do?", "I can answer general knowledge questions, tech questions, and common FAQs. Just ask!"),
    ("Who created you?", "I was built by Charan as part of the CodeAlpha AI Internship."),
    ("Thank you", "You're welcome! Let me know if you have more questions."),
    ("Bye", "Goodbye! Come back anytime you have a question."),

    # General knowledge
    ("What is the capital of France?", "The capital of France is Paris."),
    ("What is the capital of India?", "The capital of India is New Delhi."),
    ("What is the largest planet in the solar system?", "Jupiter is the largest planet in the solar system."),
    ("What is the smallest planet in the solar system?", "Mercury is the smallest planet in the solar system."),
    ("How many continents are there?", "There are seven continents: Africa, Antarctica, Asia, Australia, Europe, North America, and South America."),
    ("What is the tallest mountain in the world?", "Mount Everest is the tallest mountain in the world, at about 8,849 meters."),
    ("What is the longest river in the world?", "The Nile River is generally considered the longest river in the world."),
    ("Who wrote Romeo and Juliet?", "William Shakespeare wrote Romeo and Juliet."),
    ("Who painted the Mona Lisa?", "Leonardo da Vinci painted the Mona Lisa."),
    ("What is the speed of light?", "The speed of light in a vacuum is about 299,792 kilometers per second."),
    ("What is the boiling point of water?", "Water boils at 100 degrees Celsius (212 degrees Fahrenheit) at sea level."),
    ("What is the freezing point of water?", "Water freezes at 0 degrees Celsius (32 degrees Fahrenheit)."),
    ("How many planets are in the solar system?", "There are eight planets in the solar system."),
    ("What is the currency of Japan?", "The currency of Japan is the yen."),
    ("What is the national animal of India?", "The national animal of India is the Bengal tiger."),

    # Science / tech
    ("What is artificial intelligence?", "Artificial intelligence is the field of computer science focused on building systems that can perform tasks that typically require human intelligence."),
    ("What is machine learning?", "Machine learning is a subset of AI where systems learn patterns from data instead of being explicitly programmed."),
    ("What is deep learning?", "Deep learning is a subset of machine learning that uses multi-layered neural networks to learn complex patterns."),
    ("What is Python?", "Python is a popular, easy-to-read programming language widely used in AI, web development, and automation."),
    ("What is an algorithm?", "An algorithm is a step-by-step set of instructions used to solve a problem or perform a task."),
    ("What is the internet?", "The internet is a global network of interconnected computers that communicate using standardized protocols."),
    ("What is a database?", "A database is an organized collection of structured data stored electronically for easy access and management."),
    ("What is cloud computing?", "Cloud computing is the delivery of computing services like storage and processing over the internet."),
    ("What is an API?", "An API (Application Programming Interface) lets different software applications communicate with each other."),
    ("What is NLP?", "NLP (Natural Language Processing) is a field of AI focused on enabling computers to understand and process human language."),
    ("What is a neural network?", "A neural network is a computing system inspired by the human brain, made up of layers of connected nodes that learn from data."),
    ("What is open source software?", "Open source software is software whose source code is publicly available for anyone to view, use, and modify."),

    # Study / general assistant style
    ("How do I improve my programming skills?", "Practice consistently, build real projects, read others' code, and work through coding challenges."),
    ("What is the best way to learn Python?", "Start with the basics, build small projects, and gradually work on larger, real-world applications."),
    ("What is a good resume tip?", "Keep it concise, highlight measurable achievements, and tailor it to the specific role you're applying for."),
    ("How do I stay motivated while studying?", "Set small achievable goals, take regular breaks, and track your progress to stay motivated."),
    ("What is time management?", "Time management is the process of planning and organizing how to divide your time between tasks effectively."),

    # Misc common questions
    ("What day is it today?", "I don't have access to real-time data, but you can check your device's clock for today's date."),
    ("What is the weather today?", "I don't have live weather access, but you can check a weather app or website for current conditions."),
    ("Tell me a joke", "Why do programmers prefer dark mode? Because light attracts bugs!"),
    ("What is your favorite color?", "As an AI, I don't have preferences, but I do like a nice shade of blue!"),
    ("Are you a real person?", "No, I'm an AI chatbot — Crakker — built to answer questions, not a real person."),
]