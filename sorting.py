class QuickSort:
    @staticmethod
    def sort_by_name(arr):
        """Participant names akuru pilivelata (Alphabetical) sort kirima"""
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x['name'].lower() < pivot['name'].lower()]
        middle = [x for x in arr if x['name'].lower() == pivot['name'].lower()]
        right = [x for x in arr if x['name'].lower() > pivot['name'].lower()]
        return QuickSort.sort_by_name(left) + middle + QuickSort.sort_by_name(right)

    @staticmethod
    def sort_by_id(arr):
        """Participant IDs pilivelata sort kirima"""
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if str(x['id']) < str(pivot['id'])]
        middle = [x for x in arr if str(x['id']) == str(pivot['id'])]
        right = [x for x in arr if str(x['id']) > str(pivot['id'])]
        return QuickSort.sort_by_id(left) + middle + QuickSort.sort_by_id(right)