def say_hello(name):
    """
    Prints a greeting with the provided name
    
    :param name (str): The user name

    :raises ValueError: if the name is empty
    :returns: None
    :rtype: None
    """
    if name:
        print(f"Hello, {name}")
    else:
        raise ValueError("Name cannot be empty")

if __name__ == "__main__":
    try:
        name = input("What's your name?: ").strip()
        say_hello(name)
    except ValueError as e:
        print(f"Error: {e}")
