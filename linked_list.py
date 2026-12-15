class Node:
    def __init__(self, participant_id, name):
        self.id = participant_id
        self.name = name
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add_participant(self, participant_id, name):
        """Aluth participant kenek linked list ekata add kirima"""
        new_node = Node(participant_id, name)
        if not self.head:
            self.head = new_node
            return True
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        return True

    def delete_participant(self, identifier):
        """Name eka ho ID eka magin participant kenek delete kirima"""
        curr = self.head
        prev = None
        while curr:
            if str(curr.id) == str(identifier) or curr.name.lower() == str(identifier).lower():
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                return True, f"Participant '{curr.name}' deleted."
            prev = curr
            curr = curr.next
        return False, "Participant not found."

    def search_participant(self, identifier):
        """Name eka ho ID eka magin participant kenek search kirima"""
        curr = self.head
        while curr:
            if str(curr.id) == str(identifier) or curr.name.lower() == str(identifier).lower():
                return curr
            curr = curr.next
        return None

    def get_all_participants(self):
        """Okkoma participants la list ekak widiyata ganeema"""
        participants = []
        curr = self.head
        while curr:
            participants.append({'id': curr.id, 'name': curr.name})
            curr = curr.next
        return participants