def FindDayWinner(winners):
    count1 = 0
    count2 = 0
    for i in range(len(winners)):
        if winners[i] == 'Team1':
            count1+=1
        elif winners[i] == 'Team2':
            count2+=1
    if count1>count2:
        print('The winner of the day is Team1')
    elif count2>count1:
        print('The winner of the day is Team2')
    elif count1==count2:
        print('tie')
winners = input('Enter the winner of each match: ').split(' ')
FindDayWinner(winners)
