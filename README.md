I recommend you watch a video on simple non-perpendicular linear regression to understand how this works, but other than that there is no better way to undesrtand it by making ur own variation (maybe using the a different method such as an evolutionary algorithm that generates random lines, keeps the best ones and end the worst), lol this is such a cool idea I migh even try this.

AI: As someone still learning I did use AI to double check my code, however all of it has been written by me.

For use you can add your own CSV in the 2nd cell and just press run and it will still probably not work, you need to adjust the learning rate (im still working on how to do this, so it might take a couple gueses).

What on earth does it do: This is a linear regression algorithm that uses the partial derivative of the perpendicular distance to a line of equation y =mx+c to sum how sensitive each point is to change in both x and c (partiual derivatives are with respect to x and c).

Gradient descent is then used in order to minimise how sensitive the points are to the m and c of the line

This is a linear model, made even more rudimentary by the fact that it has no adapitve learning rate (u kina have to guess it and ik this is inconvenient so im working on it)

The funny thing is I had to make a csv (x,y) generator since no website allows me to generate random points distributed normally around a line on the scale of 16 million points

What I need to improve:
- I really need to find a better way to establish a stable learning rate
- Correctly and thoroughly benchmark all of the constants I use that I kinda guessed

What is next:
- My next project will be to make a non-linear regression optimiser (using parabolas of the form y = ax^2 + bx +c)
- I need to make a mini keyboard with the arrow keys as I have a 60% keyboard and it literally the only downside
- Wanna try some AI stuff
- Wanna try and make an evolutionarry optimiser (only the fittest survive type shi.... stuff)

![example of line](./ASSETS/Example%20of%20line.png)

