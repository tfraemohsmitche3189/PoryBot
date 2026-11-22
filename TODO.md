# Intro
Hi my name is Tia, I go by MewTia online. This is my very first Discord bot so please be nice :)

This is a dice roller bot meant as an aid for the TTRPG Pokeymanz. Eventually, I'd like to add other features to it, outlined in the TODO. But because I am very much an amateur, please
expect this to be updated slow, and for there to be a number of bugs. I'm still learning!

This was forked from the Open Source TTRPG aid Progbot, at the repository <https://github.com/gskbladez/PROGBOT_CODE_DUMP>. Many thanks to their developers, with a special thanks to
TG, who patiently explained parts of the code I didn't understand and sat on call with me while I suffered.

# TODO List
- Change the dice math so that it works off of Pokeymanz rules
  - Two dice, of differing size 
  - Dice explode by default
  - Maybe a success threshold? 4 by default?
- Take out the Netbattlers-specific calls, like chips and NPCs
- Add an Edges call, that looks up an Edge for you and pastes the description in the chat
- Add a Hinderances call, that looks up a Hinderance for you and pastes the description in the chat
  - Maybe have it post the truncated version from the sheets by default, and a "full" version that can be queried?
- Type Weakness/Super Effective lookup!!
  - Query a type, it posts what the type is super effective against and by

### Known Bugs
- Progbot can't handle decimals at all
- Weird rr 3, 69d6>6 underflow bug; third output is cut off
  - `[war]` Turns out it's a discord limitation- each message can only have a maximum of 198 markdown elements it can send before it cuts everything after the last field off.
  - `[war]` considering having `>rr` split each roll into a new message to work around this, though this still leaves us with functionally a <=198 dice limit no matter what we do.
  - `[war]` for `>r` I guess we could theoretically truncate the very last field and use a different notation after a certain point, or maybe split a roll every 150 elements into new messages, but idk, i don't know of many games that use dice this complicated.
  - `[iza]` being lazy, and just adding a CHAR_LIMIT/REROLL check to the roll commands. Throws an error if that limit is exceeded.

### Improvements

### New Features

### Potential Ideas
- Maybe an initative system based on Stoplight, with players rolling their tactics and it automatically sorting by initative?
  - CAN the spotlight system be sorted like that? Research needed
  - Called Action system possible? Would have to justify why you'd need the bot for it, else it's just easier to type the damn thing in chat
	- Then again, ProgBot has the '???' chip purely for hype and aura so like live your dreams ig
- Pokemon lookup HARD maybe. Big commitment if I can't pull it off the google sheets lookup that's already in place
  - Ditto with stuff like items and move lookup


### Notes
