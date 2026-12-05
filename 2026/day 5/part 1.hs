import Data.Char (digitToInt)
import Data.List (nub, sort)


data Button = Append Int | Times Int | Divide Int | Replace Char Char | Oct | Bksp | None
    deriving(Show, Eq)

buttons :: [Button]
-- buttons = [Append 9, Times 9, Divide 2, Replace '1' '9', Oct, Bksp]
buttons = [Times 5, Oct, Append 7, Replace '0' '9', Bksp, Append 8, Replace '1' '9', Divide 3, Times 6]


apply :: Button -> Int -> Int
apply (Append x) = (+x) . (*10)
apply (Times x) = (*x)
apply (Divide x) = flip div x
apply (Replace x y) = read . map (\v -> if x == v then y else v) . show
apply (Oct) = read . reverse . f where
    f :: Int -> String
    f 0 = "0"
    f x = show (mod x 8) ++ f (div x 8)
apply (Bksp) = flip div 10
apply (None) = id

values :: [Int]
values = [((apply f3) . (apply f2) . (apply f1)) 0 | f1 <- buttons, f2 <- buttons, f3 <- buttons]

-- >>> sum (nub values)
-- 26902

