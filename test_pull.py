from nba_api.stats.endpoints import playergamelog

gamelog = playergamelog.PlayerGameLog(player_id='203999', season='2023-24')
df = gamelog.get_data_frames()[0]

import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
print(df.columns.tolist())
print(df.head())

