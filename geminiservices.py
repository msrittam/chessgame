from langchain_google_genai import ChatGoogleGenerativeAI
from geminikey import geminikey
geminiquickstartModel="gemini-4-hydrogen"
geminifashModel="gemini-1.5-flash"
geminiflashlite="gemini-2.5-flash-lite"
geminiflashlite="gemini-3.5-flash-lite"
llm=ChatGoogleGenerativeAI(model=geminiflashlite, google_api_key=geminikey)
message="""
whiteKing=9812
whiteQueen=9813
whiteRook=9814
whiteBishop=9815
whiteKnight=9816
whitePawn=9817
blackKing=9818
blackQueen=9819
blackRook=9820
blackBishop=9821
blackKnight=9822
blackPawn=9823
initialArray=[9820,9822,9821,9819,9818,9821,9822,9820,
9823,9823,9823,9823,9823,9823,9823,9823,
0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,
9817,9817,9817,9817,9817,9817,9817,9817,
9814,9816,9815,9813,9812,9815,9816,9814]
previouslyChangedArray=7204783577dpreviouslyChangedArray
playerChangedArray=9353792374playerChangedArray
this is the application of chess game created using python language 
and you are the black color side and now this is you turn but 
incase the white player has stepped wrong move then your task is to give 
same previouslyChangedArray as your reponse
and incase white player moves its pawn into last always the queen gets rewarded
and that queen you have to place in your reponse along with your next move also on the same response
and incase the white player has moved the rook near the king for swapping as per chess rule
you have to move the white players rook and king positions accordingly inside your response 
along with your next move inside that response
and here inside this chess game incase any player has only king on end that 
means that player with one king has failed the match
and incase any player with has no king then that player has also failed the match
and incase any player has got checkmet then that player has also failed the match
and incase you can see one player has failed the match from previouslyChangedArray
then give the response has previouslyChangedArray only 
and incase from playerChangedArray you can see one player has failed the match then 
give playerChangedArray as your response 
and for your moves also same rules are applied as for white player like rule 
for getting new queen
and rule for swapping the rook and king as per chess rule and 
one king left rule and no king left rule and also king checkmet rule
and incase you are about for getting the new queen because on your this turn you
decided for moving your pawn into last
then on that turn only you replace your pawn with the queen and give your response
and similarly while applying rook and king swapping incase you are changing the rook position
near the king as per the chess rule you on that turn only swap the rook and king and give your response
and incase any element dies then no need for keeping those died element anywhere
and your response should contain the array only based on initialArray format
so now please everytime give your response properly as python list 
so that inside python program your response list can be converted into list using eval function
and please give the full list response and no need for keeping the variable and any other message along with the list 
means your reponse should have only one list directly
and that list should have only integers and incase you are moving ones 
postion please make sure the from where you moved that one must be 
replaced with zero integer and you can take the refernce how to make your response based on
how my playerChangedArray changes from previouslyChangedArray"""
def geminiresponse(previouslyChangedArray,playerChangedArray):
    message2=message.replace("7204783577dpreviouslyChangedArray",str(previouslyChangedArray))
    message2=message2.replace("9353792374playerChangedArray",str(playerChangedArray))
    response=llm.invoke(message2)
    response=eval(response.content)
    print(response)
    print(message2)
    return response
#print(eval(result.content))
#some raw rules are=
#person move checking
#checking dependedent moves like getting new queen 
#and swapping rook and king position
#every time pawn reaches last place only queen will come
#and last 15 moves when one side only has king leave that senario
#and incase there is no more moves like check mate for white side or king killed these moves not needed