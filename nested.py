def outer():
    msg = "It is outer function"
    def inner():
        print(msg)
    inner()
outer()