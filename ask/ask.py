from knowledge import facts


def ask_who(relation, known_thing):
    """Return a list of everything that fits the blank in:
       (relation, known_thing, ____)"""
    answers = []                          
    for fact in facts:                    
        if fact[0] == relation and fact[1] == known_thing:
            answers.append(fact[2])      
    return answers                        


def is_true(relation, thing, other):
    """Return True if the exact fact (relation, thing, other) is in the knowledge base."""
    return (relation, thing, other) in facts


if __name__ == "__main__":
    print("=== ask_who ===")
    print("Where can you go from the Main Gate?      ->", ask_who("connects_to", "Main Gate"))
    print("What does the Library offer?              ->", ask_who("offers", "Library"))
    print("What kind of place is the Science Lab?    ->", ask_who("is_a", "Science Lab"))

    print("\n=== is_true ===")
    print("Library connects to Administration Block? ->", is_true("connects_to", "Library", "Administration Block"))
    print("Library connects to Cafeteria?            ->", is_true("connects_to", "Library", "Cafeteria"))
    print("Cafeteria offers Meals?                   ->", is_true("offers", "Cafeteria", "Meals"))
    print("Cafeteria offers Study?                   ->", is_true("offers", "Cafeteria", "Study"))