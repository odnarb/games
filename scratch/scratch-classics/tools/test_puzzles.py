import smoke,json
for i in range(36):
    player=smoke.Playback('build/03-Minesweeper.sb3',seed=121+i)
    player.fire("flagclicked")
    player.tick(2)
    player.key('space')
    player.tick(2)
    def click(pos):
        player.fire('thisspriteclicked',sprite='Cell'+str(pos+1))
        player.tick(1)
    click(i)
    click(i)
    player.tick(60)
    values=player.values()
    field=values['Field']
    assert field[i]=='0' and 0<values['Safe Left']<30 and values['Sweeping']==0,(i,field,values)
    bomb=field.find("9")
    player.mouse={'x':player.targets[bomb+1]['x'],'y':player.targets[bomb+1]['y']}
    player.key('f')
    click(bomb)
    assert player.values()['playing']==1
    player.key('f')
    if i%2:
        click(bomb)
        player.tick(3)
        assert player.values()['playing']==0 and player.targets[bomb+1]['currentCostume']==2
    else:
        for j,v in enumerate(field):
            if v!='9':
                click(j)
                player.tick(25)
        assert player.values()['Safe Left']==0 and player.values()['playing']==0 and player.targets[bomb+1]['currentCostume']==1
    player.key('space')
    player.tick(3)
    assert player.values()['Safe Left']==30 and all(t['currentCostume']==0 for t in player.targets[1:37])
print('Mines 36 first-click positions, flag/lose, wins, repeat click and restarts all passed')
player=smoke.Playback('build/04-Stack-Shift.sb3')
player.fire("flagclicked")
player.tick(2)
player.key('space')
player.tick(2)
v=player.values()
preview=player.byname['Up next']
assert preview['currentCostume']==v['Next shape']-1
assert all(player.byname[f'Active{i}']['currentCostume']==v['Type']-1 for i in range(1,5))
print(v)
player.key('left arrow')
assert player.values()['PX']==v['PX']-1
player.key('right arrow')
assert player.values()['PX']==v['PX']
player.key('up arrow')
assert player.values()['Rot']==1
player.key('down arrow')
assert player.values()['PY']==11
player.tick(180)
assert player.values()['Type']==v['Next shape']
board=next(value[1] for value in player.stage['lists'].values() if value[0]=='Board')
assert board.count(v['Type'])==4
print('Stack controls, preview and dropped shapes passed')
for k in range(10):board[k]=2
player.tick(220)
assert player.values()['Score']>100
player.tick(3000)
assert player.values()['playing']==0
player.key('space')
player.tick(3)
assert player.values()['playing']==1 and board.count(0)==160
print('Row clear, game over and restart passed')
