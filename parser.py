from argparse import ArgumentParser, Namespace

parser = ArgumentParser()
parser.usage= 'The program to check if the number is prime or not.'
parser.add_argument('a',type= int,help='The number to check.')
parser.add_argument('-v','--verbose',action='count',
                    help='Provides a verpose description. Use -vv for extra verbose.')
args: Namespace = parser.parse_args()
for i in range(2,args.a):
    if args.a % i == 0 :
        result = 'NO!'
        break
    else :
        i+=1
    result = 'YES!'

match args.verbose:
    case 1 :
        print({result})
    case 2 :
        print(f'Is num {args.a} prime? {result}')
    case _:
        print({result})
    




    


