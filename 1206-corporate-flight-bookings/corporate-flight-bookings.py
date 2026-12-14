class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        diff_arr=[0]*(n+1)
        for book in bookings:
            diff_arr[book[0]-1]+=book[2]
            diff_arr[book[1]]-=book[2]
        for i in range(1,len(diff_arr)):
            diff_arr[i]+=diff_arr[i-1]
        return diff_arr[:-1]
        