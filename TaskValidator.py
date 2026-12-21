class TaskValidator:
    def __init__(self):
        pass

    def title_length(self, title):
        if len(title) > 50:
            return False
        else:
            return True 

    # if title consissts of only spaces, strip it and consider it empty
    def is_title_empty(self, title):
        if title == None:
            return True

        # if the previous statement is true, then the rest won't execute
        if title.strip() == "":
            return True
        else:
            return False
