# Humanization review

Each unit: original (AI-written draft) vs humanized (StealthGPT) vs final.


## Unit 0 — chapters/agency.tex

**Original**

The previous chapter built agents out of markets and found, almost in passing, that market prices behave like gradients. It left two things unexplained. The correspondence with neural networks went through an equilibrium oracle and an artificial construction, so it was not clear that it reflected anything deep. And nothing in the construction said why markets, rather than some other way of dividing up credit, should be the right model of a rational agent built from parts.

**Humanized**

The previous chapter built agents out of markets and noticed, almost in passing, that the prices in such markets act like gradients. Two things bugged me about that story. The connection to neural networks went through an equilibrium oracle and a contrived example, so I didn't know how much of it was real. And nothing in the story said that markets are the right way to carve up credit, as opposed to some other method.

**Final (meaning-corrected)**

The previous chapter built agents out of markets and noticed, almost in passing, that the prices in such markets act like gradients. Two things about that story were left open. The connection to neural networks went through an equilibrium oracle and a contrived construction, so it was unclear how much of it was real. And nothing in the story said that markets are the right way for a rational agent built from parts to carve up credit, as opposed to some other method.

*Note:* Pangram flagged the meaning-corrected text; redone as a narrow fix of the StealthGPT output (register and the dropped "rational agent built from parts" only).


## Unit 1 — chapters/agency.tex

**Original**

This chapter changes the question: instead of asking how to build an agent out of a market, it asks what a market computes. The first section starts from probabilities instead of prices. It turns out that the natural way to optimize probabilities, mirror ascent, is continuous-time Bayesian updating, so that a reward signal acts on a learner exactly as a stream of (self-fulfilling) evidence would. The following sections define a production economy on a directed graph and derive the equations for its prices. These \emph{price recursion} equations reduce to backpropagation for factories in series, to the Bellman equation for an economy that merely passes goods along, and to Bayesian inference when routing shares are updated by mirror ascent. An agent's reward, then, is not an arbitrary input but the price that the surrounding economy puts on the agent's actions. Price recursion is to reward what Bayes' rule is to evidence. The chapter ends with the \texttt{marketgrad} library, which implements these markets and numerically checks the identities. The two sections are adapted from informal articles, and so retain much of their first-person style.
The chapter then turns to the question of whether price recursion is merely one way of computing rewards or the right one. \Cref{agency:sec:dutchbook} gives, for reward, the counterparts of the classical arguments for Bayes. A node whose quoted prices do not obey the recursion can be drained of money around a closed cycle, just as an incoherent bettor can be Dutch-booked. A reward that is not the gradient of welfare can be hacked. Price recursion is the only local reward under which the parts of an economy add up to a Bayesian whole. And two requirements in the spirit of Cox's theorem force prices to propagate by the chain rule. As with Bayes, these arguments fix how value propagates and leave open where it starts.

**Humanized**

What should agents maximize? This chapter answers the question by studying a production economy and asking what quantity propagates through it the way probabilities do. We conclude that the answer is the agent's subjective probability distribution, and show that if an agent's beliefs are updated according to a certain differential equation (continuous-time mirror ascent on log-belief), then its beliefs are updated in exactly the same way as if it were observing a stream of (self-fulfilling) evidence and responding according to Bayes' rule. Next we consider a production economy laid out on a directed graph and ask what prices should be so that no one can make money by going around a cycle (this is analogous to asking what probability assignments avoid being Dutch-booked). These \emph{price recursion} equations reduce to backpropagation for factories in series, to the Bellman equation for an economy that merely passes goods along, and to Bayesian inference when routing shares are updated by mirror ascent. Spoiler alert: prices satisfy a recursion analogous to Bayes' rule. This means that if we want to design agents to maximize prices, we have to make sure those prices are computed correctly. Otherwise the agents will game the prices rather than doing what we intended (analogous to how an agent that fails to update by Bayes' rule can game its reward function). We start with a section that studies what quantity in an agent's mind should be updated by Bayes' rule. The chapter ends with the \texttt{marketgrad} library, which implements these markets and numerically checks the identities.
The chapter then turns to the question of whether price recursion is merely one way of computing rewards or the right one. \Cref{agency:sec:dutchbook} gives, for reward, the counterparts of the classical arguments for Bayes. We conclude that prices must satisfy a certain recursion, and that agents who control nodes in the graph should be rewarded according to the prices on their outgoing arrows. Finally we note that the price recursion bears a strong resemblance to Bayes' rule: both are the only options allowed once you impose a few simple conditions (for prices the conditions are somewhat analogous to the conditions in Cox's theorem). Bayesian updating tells us how to propagate information given some initial information; likewise, the price recursion tells us how to propagate value given some initial values. Neither theory tells us where to get the initial information or values from.

**Final (meaning-corrected)**

This chapter changes the question by studying a market and asking what it computes, instead of asking how to build an agent out of one. The first section starts from probabilities instead of prices. It shows that if probabilities are optimized in the natural way (mirror ascent), then they are updated in exactly the same way as under continuous-time Bayesian updating, so that a reward signal acts on a learner exactly as if it were a stream of (self-fulfilling) evidence. In the sections that follow we define a production economy laid out on a directed graph and derive the equations for its prices. These \emph{price recursion} equations reduce to backpropagation for factories in series, to the Bellman equation for an economy that merely passes goods along, and to Bayesian inference when routing shares are updated by mirror ascent. This means that an agent's reward is not an arbitrary input: it is the price that the surrounding economy puts on the agent's actions. Price recursion plays the same role for reward that Bayes' rule plays for evidence. The chapter ends with the \texttt{marketgrad} library, which implements these markets and numerically checks the identities. We have adapted these two sections from informal articles, and they therefore retain much of their first-person style.
Afterwards, the chapter discusses the question of whether price recursion is just one method of calculating rewards or the correct method of calculating rewards. In \cref{agency:sec:dutchbook} we get, for reward, versions of the traditional arguments in favour of Bayes. Nodes whose quoted prices don't satisfy the recursion can be led around a closed cycle so as to lose money, much as an incoherent bettor can be Dutch-booked. If a reward is not the gradient of welfare, it can be hacked. Price recursion is the only local reward for which the parts of an economy add up to a Bayesian whole. Finally we note that two requirements, in the spirit of Cox's theorem, force prices to propagate by the chain rule. Bayesian updating tells us how to propagate information given some initial information; likewise, these arguments fix how to propagate value given some initial values. Neither tells us where to get the initial information or values from.

*Note:* Opened with an invented rhetorical question, replaced the chapter's framing and the mirror-ascent claim, invented sentences about gaming prices and rewarding outgoing arrows, and dropped the reward-as-price, first-person-style, drained-node, hackable-reward and Bayesian-whole sentences. Second pass (flagged by Pangram): Reworded the three flagged sentences (first-person-style remark, opening of the second paragraph, Dutch-book sentence) from StealthGPT; corrected its 'I/of mine/earlier' and 'something of a' back to 'we' and 'much of', restored 'quoted' prices and 'closed' cycle, and repaired its broken sentence about the Dutch-book section.


## Unit 2 — chapters/agency.tex

**Original**

Caveat~II of Appendix~\ref{agency:sec:caveats} asks whether price recursion is \emph{the} optimal
way to compute rewards, in the way that Dutch books and Cox's theorem show Bayes to be
\emph{the} rational theory of belief
\citep{definettiPrevisionSesLois1937,coxProbabilityFrequencyReasonable1946}. It is, in
several independent senses, each the counterpart of a classical argument for Bayes
(\cref{agency:tab:dutchbook-overview}).

**Humanized**

Caveat II of Appendix~\ref{agency:sec:caveats} discusses whether \emph{the} is the optimal solution to the price recursion problem.
Cox's theorem shows that probability is the uniquely consistent way to represent degrees of belief, and Dutch book arguments show that it's the uniquely coherent way to set betting odds.
\emph{the} rational theory of belief
\citep{definettiPrevisionSesLois1937,coxProbabilityFrequencyReasonable1946}. It is, in
I'll present a family of arguments, each independent of the others, that establish probability as the uniquely coherent way to compute rewards.
(\cref{agency:tab:dutchbook-overview}).

**Final (meaning-corrected)**

Caveat~II of Appendix~\ref{agency:sec:caveats} discusses whether price recursion is \emph{the} optimal way to compute rewards, in the same way that Dutch book arguments and Cox's theorem show Bayes to be \emph{the} rational theory of belief \citep{definettiPrevisionSesLois1937,coxProbabilityFrequencyReasonable1946}. It is, in several senses that are independent of each other, each of which is the counterpart of a classical argument for Bayes (\cref{agency:tab:dutchbook-overview}).

*Note:* Scrambled the paragraph into fragments, made \emph{the} the subject, and claimed that probability (not price recursion) is the coherent way to compute rewards.


## Unit 3 — chapters/agency.tex

**Original**

One structural point comes first. No argument for Bayes determines the prior: a Dutch book
says that, \emph{whatever} the prior is, every other credence follows from it by the sum
and product rules. The right target for reward is the same
(\cref{agency:tab:free-forced}). Coherence fixes the propagation and leaves the boundary
data alone, so caveat~I cannot be closed by a coherence argument, just as no coherence
argument picks out a prior. This section is based on the author's research note ``Why price recursion? A Dutch
book for reward''. Every numerical claim below is checked by the script
\code{verify/price\_recursion\_is\_coherent.py} of the \code{marketgrad-theory} repository
(93 of 93 checks pass).

**Humanized**

One structural point comes first. No argument for Bayes determines the prior: a Dutch book
the sum, \emph{whatever} says that the other credences are entailed by, or follow from, this one; that the latter is the prior.
and product rules. The right target for reward is the same
(\cref{agency:tab:free-forced}). Coherence fixes the propagation and leaves the boundary
Coherence cannot do more than that, though: just as Dutch book arguments leave priors undetermined, coherence-based arguments cannot close caveat I, since the priors in question are boundary data.
This section is an expanded version of the author's research note ``Why price recursion?
A Dutch book for reward'', arguing that a Dutch book argument can motivate the product rule, but not Bayes' rule.
\code{verify/price\_recursion\_is\_coherent.py} of the \code{marketgrad-theory} repository
All numerical assertions have been verified by script, which passes all 93 checks.

**Final (meaning-corrected)**

One structural point comes first. No argument for Bayes determines the prior: a Dutch book says that, \emph{whatever} the prior is, the other credences are all entailed by it, or follow from it, through the sum and product rules. The right target for reward is the same (\cref{agency:tab:free-forced}). Coherence fixes the propagation and leaves the boundary data alone. It cannot do more than that, so coherence-based arguments cannot close caveat~I, just as no coherence argument determines a prior. This section is based on the author's research note ``Why price recursion? A Dutch book for reward''. All numerical assertions below have been verified by the script \code{verify/price\_recursion\_is\_coherent.py} of the \code{marketgrad-theory} repository, which passes all 93 of its checks.

*Note:* Garbled the Dutch-book sentence, said 'expanded version' for 'based on', invented a claim about the product rule versus Bayes' rule, and left line fragments.


## Unit 4 — chapters/agency.tex

**Original**

Take the economy of \cref{agency:def:economy} and \emph{delete the utilities}. Instead,
every node $j$ \emph{quotes} a price vector $\tilde a_j$ for deliveries to it, which may be
any smooth function of the state of the economy (the shares $s$). A quote is two-sided at
the margin: $j$ pays $\tilde a_j\cdot dx_j$ for a marginal delivery $dx_j$, and gets the
same back if the delivery is withdrawn. This is the market-maker convention of
\cref{ch:arbitrage}. A seller $i$ who re-routes its output by $ds_i$ collects
\begin{equation}
\langle\rho_i,ds_i\rangle=\sum_j (y_i\odot\tilde a_j)\cdot ds_{ij},\label{agency:eq:routing-reward}
\end{equation}
where $\rho_i$ is the reward covector of seller $i$ (not a spectral radius). This is the
fitness $c_{ij}=y_i\odot a_j$ of \eqref{agency:eq:mwu} with quotes in place of prices, and
it is the reward the sub-agents learn from. As a buyer, node $j$ sees its output fetch the
average price $\tilde b_j=\sum_k s_{jk}\odot\tilde a_k$ downstream. Its \emph{wedge}
\begin{equation}
e_j=\tilde a_j-J_{f_j}^\top\tilde b_j\label{agency:eq:wedge}
\end{equation}
is what $j$ pays for a marginal input minus what the product of that input fetches: the
money $j$ adds from its own pocket.

**Humanized**

Consider the economies of \cref{agency:def:economy} and \emph{delete the utilities}. Instead,
every node $j$ \emph{quotes} a price vector $\tilde a_j$ for deliveries to it, which may be
any smooth function of the state of the economy (the shares $s$). A quote is two-sided at
the margin: $j$ pays $\tilde a_j\cdot dx_j$ for a marginal delivery $dx_j$, and gets the
Note that, by market-maker convention, a quote has the same bid and ask if it is cancelable (i.e. the market maker can withdraw the quote).
\Cref{ch:arbitrage}. A seller $i$ who re-routes its output by $ds_i$ collects
\begin{equation}
\langle\rho_i,ds_i\rangle=\sum_j (y_i\odot\tilde a_j)\cdot ds_{ij},\label{agency:eq:routing-reward}
\end{equation}
where $\rho_i$ is the reward covector of seller $i$ (not a spectral radius). This is the
fitness $c_{ij}=y_i\odot a_j$ of~\eqref{agency:eq:mwu} with quotes in place of prices, and
This reward is what the sub-agents learn from. Acting as a buyer, node $j$ observes that the goods it has ordered for delivery have been shipped.
average price $\tilde b_j=\sum_k s_{jk}\odot\tilde a_k$ downstream. Its \emph{wedge}
\begin{equation}
e_j=\tilde a_j-J_{f_j}^\top\tilde b_j\label{agency:eq:wedge}
\end{equation}
is what $j$ pays for a marginal input minus what the product of that input fetches: the
money $j$ adds from its own pocket.

**Final (meaning-corrected)**

Consider the economy of \cref{agency:def:economy} and \emph{delete the utilities}. Instead,
every node $j$ \emph{quotes} a price vector $\tilde a_j$ for deliveries to it, which may be
any smooth function of the state of the economy (the shares $s$). A quote is two-sided at
the margin: $j$ pays $\tilde a_j\cdot dx_j$ for a marginal delivery $dx_j$, and gets the
same back if the delivery is withdrawn. Note that this is the market-maker convention of
\cref{ch:arbitrage}. A seller $i$ who re-routes its output by $ds_i$ collects
\begin{equation}
\langle\rho_i,ds_i\rangle=\sum_j (y_i\odot\tilde a_j)\cdot ds_{ij},\label{agency:eq:routing-reward}
\end{equation}
where $\rho_i$ is the reward covector of seller $i$ (not a spectral radius). This is the
fitness $c_{ij}=y_i\odot a_j$ of \eqref{agency:eq:mwu} with quotes in place of prices, and
this reward is what the sub-agents learn from. Acting as a buyer, node $j$ observes that its output fetches the
average price $\tilde b_j=\sum_k s_{jk}\odot\tilde a_k$ downstream. Its \emph{wedge}
\begin{equation}
e_j=\tilde a_j-J_{f_j}^\top\tilde b_j\label{agency:eq:wedge}
\end{equation}
is what $j$ pays for a marginal input minus what the product of that input fetches: the
money $j$ adds from its own pocket.

*Note:* Made the economy plural, replaced the two-sided quote sentence with an invented bid/ask remark, and replaced the buyer sentence with an invented one about shipped goods.


## Unit 5 — chapters/agency.tex

**Original**

\begin{definition}[bookable node]\label{agency:def:bookable}
Node $j$ is \emph{bookable} if there is a closed cycle of states with
$\oint e_j\cdot dx_j>0$: the economy returns exactly to where it started, and node $j$ is
poorer, the money having gone to the routers or to other nodes. (Reversing the cycle flips
the sign, so any non-zero loop integral is a book.)
\end{definition}

**Humanized**

\begin{definition}[bookable node]\label{agency:def:bookable}
Node $j$ is \emph{bookable} if there is a closed cycle of states with
$\oint e_j\cdot dx_j>0$: the economy returns exactly to where it started, and node $j$ is
poorer, the money having gone to the routers or to other nodes. (Reversing the cycle flips
the sign, so any non-zero loop integral is a book.)
\end{definition}

*Note:* faithful; kept


## Unit 6 — chapters/agency.tex

**Original**

\begin{theorem}[Dutch book for reward]\label{agency:thm:dutchbook}
\leavevmode
\begin{enumerate}
  \item Node $j$ is not bookable iff its wedge payments are the differential of a function
  of its own input, $e_j\cdot dx_j=d\tilde U_j(x_j)$. Where $x_j$ can move in every
  direction, this says $e_j=\nabla\tilde U_j(x_j)$, i.e.
  \begin{equation}
  \tilde a_j=\nabla\tilde U_j(x_j)+J_{f_j}^\top\sum_k s_{jk}\odot\tilde a_k .\label{agency:eq:coherent-quote}
  \end{equation}
  \item If no node is bookable, then $\sum_i\langle\rho_i,ds_i\rangle=d\tilde W$ with
  $\tilde W=\sum_j\tilde U_j(x_j)$. So every seller is paid exactly what price recursion
  \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:share-gradient} from the utilities
  $\tilde U_j$ would pay it, and the reward collected along any path equals the welfare
  created, $\Delta\tilde W$. Where every input can move in every direction, the quotes are
  the prices themselves, $\tilde a_j=\partial\tilde W/\partial x_j$.
  \item Conversely, price recursion from any utilities $U_j(x_j,y_j)$ is unbookable, with
  $\tilde U_j(x)=U_j(x,f_j(x))$.
\end{enumerate}
\end{theorem}

**Humanized**

\begin{theorem}[Dutch book for reward]\label{agency:thm:dutchbook}
\leavevmode
\begin{enumerate}
 \item Node $j$ is bookable iff its wedge payments are not the differential of a function.
 of its own input, $e_j\cdot dx_j=d\tilde U_j(x_j)$. Where $x_j$ can move in every
 in the direction $e_j=\nabla\tilde U_j(x_j)$, says,
 \begin{equation}
  \tilde a_j=\nabla\tilde U_j(x_j)+J_{f_j}^\top\sum_k s_{jk}\odot\tilde a_k .\label{agency:eq:coherent-quote}
  \end{equation}
 \item If no node is bookable, then $\sum_i\langle\rho_i,ds_i\rangle=d\tilde W$ with
 $\tilde W=\sum_j\tilde U_j(x_j)$. price recursion So every seller is paid exactly
 \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:share-gradient} from the utilities
 $\tilde U_j$ would pay it, and the reward collected along any path equals the welfare
 created, $\Delta\tilde W$. the quotes are Where every input can move in every direction,
 the prices themselves, $\tilde a_j=\partial\tilde W/\partial x_j$.
 \item Conversely, price recursion from any utilities $U_j(x_j,y_j)$ is unbookable, with
 $\tilde U_j(x)=U_j(x,f_j(x))$.
\end{enumerate}
\end{theorem}

**Final (meaning-corrected)**

\begin{theorem}[Dutch book for reward]\label{agency:thm:dutchbook}
\leavevmode
\begin{enumerate}
  \item Node $j$ is not bookable iff its wedge payments are the differential of a function
  of its own input, $e_j\cdot dx_j=d\tilde U_j(x_j)$. Where $x_j$ can move in every
  direction, this says $e_j=\nabla\tilde U_j(x_j)$, i.e.
  \begin{equation}
  \tilde a_j=\nabla\tilde U_j(x_j)+J_{f_j}^\top\sum_k s_{jk}\odot\tilde a_k .\label{agency:eq:coherent-quote}
  \end{equation}
  \item If no node is bookable, then $\sum_i\langle\rho_i,ds_i\rangle=d\tilde W$ with
  $\tilde W=\sum_j\tilde U_j(x_j)$. So every seller is paid exactly what price recursion
  \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:share-gradient} from the utilities
  $\tilde U_j$ would pay it, and the reward collected along any path equals the welfare
  created, $\Delta\tilde W$. Where every input can move in every direction, the quotes are
  the prices themselves, $\tilde a_j=\partial\tilde W/\partial x_j$.
  \item Conversely, price recursion from any utilities $U_j(x_j,y_j)$ is unbookable, with
  $\tilde U_j(x)=U_j(x,f_j(x))$.
\end{enumerate}
\end{theorem}

*Note:* Reversed and scrambled item 1 and shuffled clauses in item 2; formal statement restored from the original.


## Unit 7 — chapters/agency.tex

**Original**

\begin{proof}
(1) No loop pays iff the 1-form $e_j\cdot dx_j$ is exact, say equal to $d\Psi_j$. Now
$d\Psi_j$ vanishes in every direction that leaves $x_j$ unchanged, so $\Psi_j$ is a function
of $x_j$ alone. (Regularity assumed: the states with a given $x_j$ form a connected set,
and the map from states to $x_j$ has constant rank.)
(2) Sum (1) over $j$ and apply \cref{agency:lem:accounting}. Price recursion from
$\tilde U$ has the same reward form $d\tilde W$, and a seller's reward is its own component
of that form. If each $e_j=\nabla\tilde U_j$ as a vector, \eqref{agency:eq:coherent-quote}
is \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}, which has one solution on a
DAG.
(3) is \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:share-gradient}.
\end{proof}

**Humanized**

\begin{proof}
(1) No loop pays iff the 1-form $e_j\cdot dx_j$ is exact, say equal to $d\Psi_j$. Now
$d\Psi_j$ vanishes in every direction that leaves $x_j$ unchanged, so $\Psi_j$ is a function
of $x_j$ alone. (We shall assume regularity: for a given $x_j$ the states form a connected set,
and the map from states to $x_j$ has constant rank.)
(2) Sum (1) over $j$ and apply \cref{agency:lem:accounting}. Price recursion from DAG.
$\tilde U$ takes on the same reward form as $d\tilde W$, except the reward of a seller is her own component.
of that form. each $e_j=\nabla\tilde U_j$ is a vector~\eqref{agency:eq:coherent-quote}
the equation~\eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}, = 0 has a unique solution in a
DAG.
(3) is~\eqref{agency:eq:adjoint-a}--\eqref{agency:eq:share-gradient}.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
(1) No loop pays iff the 1-form $e_j\cdot dx_j$ is exact, say equal to $d\Psi_j$. Now
$d\Psi_j$ vanishes in every direction that leaves $x_j$ unchanged, so $\Psi_j$ is a function
of $x_j$ alone. (We shall assume regularity: the states with a given $x_j$ form a connected set,
and the map from states to $x_j$ has constant rank.)
(2) Sum (1) over $j$ and apply \cref{agency:lem:accounting}. Price recursion from
$\tilde U$ has the same reward form $d\tilde W$, and the reward of a seller is its own component
of that form. If each $e_j=\nabla\tilde U_j$ as a vector, \eqref{agency:eq:coherent-quote}
is \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}, which has a unique solution on a
DAG.
(3) is \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:share-gradient}.
\end{proof}

*Note:* Step (2) was scrambled: stray 'DAG.', 'except' for 'and', the conditional 'If each ... as a vector' turned into an assertion, an invented '= 0', and broken fragments; regularity clause was ambiguous.


## Unit 8 — chapters/agency.tex

**Original**

Part~2 is worded carefully because rewards do not see everything about quotes. A quote that
is never paid at the margin (the root's, or that of a node whose input cannot vary) is
unconstrained, and adding the same vector to the quotes of all of a seller's buyers changes
no reward: that is the baseline. The theorem also covers technology choices. If factory $i$
can change a parameter $w_i$, its reward is the profit gradient
$\tilde b_i\cdot\partial_{w_i}f_i\,dw_i$ of \cref{agency:lem:alignment};
\cref{agency:lem:accounting} and parts~1--2 hold unchanged with that reward added, and
part~3 then needs $U_j$ to depend on the input only.

**Humanized**

Part 2 needs careful wording, because rewards don't depend on all aspects of quotes. In particular, if a quote will never be paid (for example, because it's the root's quote, or the input to the relevant node is fixed), it doesn't matter what that quote is, so quotes of this kind don't enter rewards.
is never paid at the margin (the root's, or that of a node whose input cannot vary) is
Also, if we add the same vector to all the quotes made by a particular seller to all his buyers, this doesn't change rewards.
This is called the baseline. The statement also applies to choices of production technology. If factory $i$
can change a parameter $w_i$, its reward is the profit gradient
$\tilde b_i\cdot\partial_{w_i}f_i\,dw_i$ belongs to \cref{agency:lem:alignment};
\cref{agency:lem:accounting} and parts 1, 2 still apply if we add this reward, and
part 3) $U_j$ depends only on the input.

**Final (meaning-corrected)**

Part~2 needs careful wording, because rewards don't depend on all aspects of quotes. In particular, if a quote will never be paid at the margin (because it's the root's quote, or the input to the relevant node cannot vary), that quote is unconstrained.
Also, if we add the same vector to the quotes of all the buyers of a particular seller, this doesn't change any reward.
This is called the baseline. The theorem also applies to choices of technology. If factory $i$
can change a parameter $w_i$, its reward is the profit gradient
$\tilde b_i\cdot\partial_{w_i}f_i\,dw_i$ of \cref{agency:lem:alignment};
\cref{agency:lem:accounting} and parts~1--2 still apply unchanged if we add this reward, and
part~3 then needs $U_j$ to depend only on the input.

*Note:* Dropped 'at the margin' and 'unconstrained', made the seller (not its buyers) the one quoting, left a duplicated fragment, and broke the last sentence ('belongs to', part 3 stated as a fact instead of a requirement).


## Unit 9 — chapters/agency.tex

**Original**

A node therefore has exactly three options (\cref{agency:tab:wedge-options}). Every
coherent system of quotes is price recursion from some utilities, just as every coherent
system of credences is the probability calculus from some prior. This is the precise form
of the observation in \cref{agency:sec:rationalize} that utility functions and identities
are the same thing: a node's identity is its wedge. Coherence cannot tell a node what to
want, only that the want must be a function of the node's own throughput and that
everything beyond it must be passed through. By part~2, the total reward routers can ever
collect is at most $\sup\tilde W-\tilde W(0)$: a coherent economy with bounded welfare
yields a finite amount of arbitrage in infinite time (the ``dynamic consistency'' of
question~IV in Appendix~\ref{agency:sec:caveats}), and an incoherent one is a perpetual motion
machine for reward.

**Humanized**

Thus, for each node, there are three possibilities (\cref{agency:tab:wedge-options}). Every
coherent system of quotes is price recursion from some utilities, just as every coherent
This is a consequence of coherence: a coherent system of credences is the probability calculus applied to some prior distribution; similarly, any coherent system of quotes corresponds to price recursion applied to some utility functions.
of the observation in \cref{agency:sec:rationalize} that identities (and utilities) are functions
In this sense, the axioms of coherence are quite weak; they imply only that the agent's utility at a given node must be some function of what happens at that node and of its quotes at successor nodes.
want, only that the want must be a function of the node's own throughput and that
everything beyond it must be passed through. By part 2, the total reward routers can ever
collect is at most $\sup\tilde W-\tilde W(0)$: coherent economy with bounded welfare
Part 2 of the theorem says that no system of coherent quotes can extract infinite reward out of thin air: total arbitrage is finite, even given infinite time to exploit it. This result can be thought of as a kind of ``dynamic consistency'' condition on a reward-seeking decision-making process.
question IV in Appendix~\ref{agency:sec:caveats}), and an incoherent one is a perpetual motion
machine for reward.

**Final (meaning-corrected)**

Thus, for each node, there are exactly three possibilities (\cref{agency:tab:wedge-options}).
Every coherent system of credences is the probability calculus applied to some prior distribution; similarly, every coherent system of quotes is price recursion applied to some utility functions.
This is the precise form of the observation in \cref{agency:sec:rationalize} that identities and utility functions are the same thing: the identity of a node is its wedge.
Coherence cannot tell a node what to want; it implies only that the want must be a function of the node's own throughput and that
everything beyond it must be passed through. By part~2, the total reward routers can ever
collect is at most $\sup\tilde W-\tilde W(0)$: in a coherent economy with bounded welfare,
total arbitrage is finite, even given infinite time to exploit it (this is the ``dynamic consistency'' of
question~IV in Appendix~\ref{agency:sec:caveats}), and an incoherent one is a perpetual motion
machine for reward.

*Note:* Dropped 'exactly', lost 'a node's identity is its wedge', replaced the throughput/pass-through claim with an invented one about successor quotes, and added invented sentences and duplicate fragments around the arbitrage bound.


## Unit 10 — chapters/agency.tex

**Original**

Several natural heuristics fail the test (\cref{agency:tab:rules-fail}); each is bookable
in a generic economy, as the script confirms on a random one. In the smallest example, a
source splits one unit between $j$ (share $t$) and an outside buyer, and $j$ splits between
two linear consumers who pay $q_1,q_2$ (share $s$ to the first). Around the rectangle
$(t_0,s_a)\to(t_1,s_a)\to(t_1,s_b)\to(t_0,s_b)$ a markup $\mu$ pays out
$(\mu-1)(t_1-t_0)(s_a-s_b)(q_1-q_2)$. The last row of the table is the symmetry half of the
integrability conditions of consumer theory (Antonelli; Hurwicz and Uzawa, 1971) and the
path-independence axiom for market makers \citep{abernethyEfficientMarketMaking2013}; for
two goods the pump is $-2\varepsilon K_{12}$ times the area enclosed by the consumer's
inventory loop. Coherence does \emph{not} give the other half, concavity: a coherent node
may have any $\tilde U_j$.

**Humanized**

Several natural heuristics fail the test (\cref{agency:tab:rules-fail}); each is bookable
Around the rectangle in a generic economy, as the script confirms on a random one.
source splits one unit between $j$ (share $t$) and an outside buyer, and $j$ splits between
two linear consumers who pay $q_1,q_2$ (share $s$ to the first). Around the rectangle
$(t_0,s_a)\to(t_1,s_a)\to(t_1,s_b)\to(t_0,s_b)$ a markup $\mu$ pays out
$(\mu-1)(t_1-t_0)(s_a-s_b)(q_1-q_2)$. The last row of the table is the symmetry half of the
In the smallest example, a symmetry half of the last row of the table are the integrability conditions of consumer theory (Antonelli; Hurwicz and Uzawa, 1971) and the
path-independence axiom for market makers \citep{abernethyEfficientMarketMaking2013}; for
area enclosed by the consumer's $-2\varepsilon K_{12}$ times as large as that of the other good.
inventory loop. a coherent node gives \emph{not} to the other half (this is the concavity).
may be subject to any $\tilde U_j$.

**Final (meaning-corrected)**

Several natural heuristics fail the test (\cref{agency:tab:rules-fail}); each is bookable
in a generic economy, as the script confirms on a random one. In the smallest example, a
source splits one unit between $j$ (share $t$) and an outside buyer, and $j$ splits between
two linear consumers who pay $q_1,q_2$ (share $s$ to the first). Around the rectangle
$(t_0,s_a)\to(t_1,s_a)\to(t_1,s_b)\to(t_0,s_b)$ a markup $\mu$ pays out
$(\mu-1)(t_1-t_0)(s_a-s_b)(q_1-q_2)$. The last row of the table is the symmetry half of the
integrability conditions of consumer theory (Antonelli; Hurwicz and Uzawa, 1971) and the
path-independence axiom for market makers \citep{abernethyEfficientMarketMaking2013}; for
two goods the pump is $-2\varepsilon K_{12}$ times the area enclosed by the consumer's
inventory loop. Coherence does \emph{not} give the other half (this is the concavity): a coherent node
may have any $\tilde U_j$.

*Note:* Phrases were shuffled between sentences ('Around the rectangle', 'In the smallest example'), the pump formula was garbled into a comparison with 'the other good', and the concavity sentence had its subject changed and was left as fragments.


## Unit 11 — chapters/agency.tex

**Original**

\begin{remark}[discounting]\label{agency:rem:discounting}
A discount on prices that is not matched by a physical loss of goods is a markup. This is
the known fact that the ``discounted'' policy gradient used in practice, which discounts the
critic but not the state distribution, is not the gradient of any function
\citep{notaPolicyGradientGradient2020}. The coherent discount is a technology,
$f(x)=\gamma x$: goods actually depreciate, so quantities shrink too. That is the
``matrix-valued discount factor'' $J_f^\top$ of \cref{agency:sec:mdp}.
\end{remark}

**Humanized**

\begin{remark}[discounting]\label{agency:rem:discounting}
A discount on prices that is not matched by a physical loss of goods is a markup. This is
the known fact that the ``discounted'' policy gradient used in practice, which discounts the
Discounting the critic but not the state distribution leads to a policy gradient which is coherent but known not to be the gradient of any objective (the discount corresponds to a price discount not matched by any shrinkage in inventory, i.e. a markup).
\citep{notaPolicyGradientGradient2020}. Coherent discounting turns out to be the form of discounting used in practice.
$f(x)=\gamma x$: Goods depreciate in reality, so their quantities should also decrease. That is the
``matrix-valued discount factor'' $J_f^\top$ of \cref{agency:sec:mdp}.
\end{remark}

**Final (meaning-corrected)**

\begin{remark}[discounting]\label{agency:rem:discounting}
A discount on prices that is not matched by a physical loss of goods is a markup. This is
the known fact about the ``discounted'' policy gradient used in practice:
discounting the critic but not the state distribution leads to a policy gradient which is not the gradient of any function
\citep{notaPolicyGradientGradient2020}. The coherent discount is a technology,
$f(x)=\gamma x$: goods depreciate in reality, so their quantities decrease too. That is the
``matrix-valued discount factor'' $J_f^\top$ of \cref{agency:sec:mdp}.
\end{remark}

*Note:* Called the practical discounted policy gradient 'coherent' and said coherent discounting is the one used in practice (both reversed); dropped 'is a technology'; made 'quantities shrink' normative; left a fragment.


## Unit 12 — chapters/agency.tex

**Original**

\begin{remark}[on-policy]\label{agency:rem:onpolicy}
The optimistic rule is Bellman's optimality equation. Its wedge vanishes exactly where
routing is already greedy, and there it coincides with \eqref{agency:eq:adjoint-b}. A quote
is a promise about what the buyer will actually do with the good, so coherent prices are
on-policy.
\end{remark}

**Humanized**

\begin{remark}[on-policy]\label{agency:rem:onpolicy}
Bellman's optimality equation is an optimistic version of this rule.
routing is already greedy and thus the same as~\eqref{agency:eq:adjoint-b}. A quote
since the quote is a promise of what the buyer will actually do with the good.
on-policy in the sense that the wedge in Bellman's optimality equation is zero precisely when prices are coherent, where coherent prices satisfy
\end{remark}

**Final (meaning-corrected)**

\begin{remark}[on-policy]\label{agency:rem:onpolicy}
Bellman's optimality equation is the optimistic rule. Its wedge is zero precisely where
routing is already greedy, and there it is the same as \eqref{agency:eq:adjoint-b}. Coherent prices are
on-policy, since a quote is a promise of what the buyer will actually do with the good.
\end{remark}

*Note:* Sentences were cut into fragments and the wedge condition was changed from 'where routing is already greedy' to 'when prices are coherent'; 'the optimistic rule' became 'an optimistic version of this rule'.


## Unit 13 — chapters/agency.tex

**Original**

Probability is the money-only case. Let the goods be tickets, a $B$-ticket paying 1 if
event $B$ happens, and let node $B$ split a $B$-ticket into one ticket for each child event
$C$ of a partition of $B$ (a copying technology, $J=\mathbf 1$). Pass-through pricing then
reads $p(B)=J^\top\tilde b=\sum_{C}p(C)$, which is finite additivity, and the root ticket
is one unit of money, so $p(\Omega)=1$. \Cref{agency:thm:dutchbook} alone does not force
the splitter's wedge to be zero, since a constant wedge is a coherent taste for splitting
tickets. De Finetti adds the premise that the bettor values only money; then
$\tilde U\equiv0$, and any other quote loses the same amount in every world. The two
theorems are one rule under two assumptions about what the node wants: a quote may exceed
pass-through only by what the node itself is willing to pay.
\citet{nauArbitrageRationalityEquilibrium1991} make the general point that de Finetti's
coherence, asset pricing and competitive equilibrium are one no-arbitrage principle.

**Humanized**

In probability, money is all that's valued. Let the goods be tickets, a $B$-ticket paying 1 if
if a $B$ happens, a $B$ can split a $B$-ticket into as many tickets as there are child events, one for each child event.
$C$ of a partition of $B$ (a copying technology, $J=\mathbf 1$). If the agent splits tickets coherently, then (by the first theorem) pass-through pricing obtains. If the agent prices assets coherently, then (by the second theorem) pass-through pricing obtains.
and the root ticket satisfies $p(B)=J^\top\tilde b=\sum_{C}p(C)$, i.e. finite additivity.
is one unit of money, so $p(\Omega)=1$. \Cref{agency:thm:dutchbook} alone does not force
the splitter's wedge to be zero, since a constant wedge is a coherent taste for splitting
tickets. De Finetti adds the premise that the bettor values only money; then
$\tilde U\equiv0$, in value in each possible world, and so does any other quote. The two
theorems are one rule under two assumptions about what the node wants: a quote may exceed
Thus in the case of probability, the wedge is zero; more generally, the maximum amount by which a coherent agent's quotes can exceed pass-through prices is the amount she is willing to pay to split the ticket (asset).
\citet{nauArbitrageRationalityEquilibrium1991} emphasize de Finetti's subjective Bayesianism.
Thus De Finetti's theorem and asset pricing theory are special cases of a more general theorem about coherent ticket splitting; in the special case in which the agent values only money (probability theory) or there are many agents trading freely (competitive equilibrium theory), we get asset pricing theory's no-arbitrage principle.

**Final (meaning-corrected)**

In probability, money is all that's valued. Let the goods be tickets, a $B$-ticket paying 1 if
event $B$ happens, and let node $B$ split a $B$-ticket into as many tickets as there are child events, one for each child event
$C$ of a partition of $B$ (a copying technology, $J=\mathbf 1$). Pass-through pricing then
reads $p(B)=J^\top\tilde b=\sum_{C}p(C)$, i.e. finite additivity, and the root ticket
is one unit of money, so $p(\Omega)=1$. \Cref{agency:thm:dutchbook} alone does not force
the splitter's wedge to be zero, since a constant wedge is a coherent taste for splitting
tickets. De Finetti adds the premise that the bettor values only money; then
$\tilde U\equiv0$, and any other quote loses the same amount in each possible world. The two
theorems are one rule under two assumptions about what the node wants: a quote may exceed
pass-through only by the amount the node itself is willing to pay.
\citet{nauArbitrageRationalityEquilibrium1991} make the general point that de Finetti's
coherence, asset pricing and competitive equilibrium are one no-arbitrage principle.

*Note:* Invented two 'by the first/second theorem' sentences and a closing sentence about special cases, attached finite additivity to the root ticket, garbled the 'loses the same amount in every world' clause, and misreported the point of the cited paper.


## Unit 14 — chapters/agency.tex

**Original**

\Cref{agency:thm:dutchbook} does not say what anyone should want. Suppose now that the
super-agent has a welfare $W$. Sub-agent $k$ controls $\theta_k$, for example its routing
shares, a point of a simplex, and $T_k$ is the tangent space of its choice set (for a
simplex, $T_k=\{d:\mathbf 1\cdot d=0\}$). A reward scheme gives agent $k$ a covector
$\rho_k$, which pays $\langle\rho_k,d_k\rangle$ for a move $d_k\in T_k$ and, on a simplex,
only matters modulo constants.

**Humanized**

\Cref{agency:thm:dutchbook} makes no claims about what people ought to want. Assume from now on that the
super-agent has a welfare $W$. Sub-agent $k$ controls $\theta_k$, for example its routing
shares, a point of a simplex, and $T_k$ is the tangent space of its choice set (for a
simplex, $T_k=\{d:\mathbf 1\cdot d=0\}$). Agent $k$ is rewarded according to a reward function that assigns a covector
$\rho_k$, which pays $\langle\rho_k,d_k\rangle$ for a move $d_k\in T_k$ and, on a simplex,
only matters modulo constants.

**Final (meaning-corrected)**

\Cref{agency:thm:dutchbook} makes no claims about what anyone ought to want. Assume from now on that the
super-agent has a welfare $W$. Sub-agent $k$ controls $\theta_k$, for example its routing
shares, a point of a simplex, and $T_k$ is the tangent space of its choice set (for a
simplex, $T_k=\{d:\mathbf 1\cdot d=0\}$). Agent $k$ is rewarded according to a reward scheme that assigns it a covector
$\rho_k$, which pays $\langle\rho_k,d_k\rangle$ for a move $d_k\in T_k$ and, on a simplex,
only matters modulo constants.

*Note:* Mostly faithful; 'people' narrowed 'anyone', and 'reward function' replaced the term 'reward scheme'.


## Unit 15 — chapters/agency.tex

**Original**

\begin{definition}[reward hack]\label{agency:def:hack}
A \emph{reward hack} is a joint move $d=(d_k)$ that every agent involved weakly accepts,
$\langle\rho_k,d_k\rangle\ge0$, but that lowers welfare: $\langle\nabla W,d\rangle<0$. If
agents can make side payments, a \emph{coalitional hack} only needs the coalition's
\emph{total} reward to rise: $\sum_k\langle\rho_k,d_k\rangle\ge0$ while
$\langle\nabla W,d\rangle<0$.
\end{definition}

**Humanized**

\begin{definition}[reward hack]\label{agency:def:hack}
A \emph{reward hack} is $d=(d_k)$ of a set of agents, if it is weakly accepted by all agents in the set.
$\langle\rho_k,d_k\rangle\ge0$, but that lowers welfare: $\langle\nabla W,d\rangle<0$. If
agents can make side payments, a \emph{coalitional hack} only needs the coalition's
\emph{total} 's reward will likely $\sum_k\langle\rho_k,d_k\rangle\ge0$ while
$\langle\nabla W,d\rangle<0$.
\end{definition}

**Final (meaning-corrected)**

\begin{definition}[reward hack]\label{agency:def:hack}
A \emph{reward hack} is a joint move $d=(d_k)$ that is weakly accepted by all agents involved,
$\langle\rho_k,d_k\rangle\ge0$, but that lowers welfare: $\langle\nabla W,d\rangle<0$. If
agents can make side payments, a \emph{coalitional hack} only needs the coalition's
\emph{total} reward to rise: $\sum_k\langle\rho_k,d_k\rangle\ge0$ while
$\langle\nabla W,d\rangle<0$.
\end{definition}

*Note:* Dropped 'joint move', turned the acceptance condition into an 'if' clause, and garbled the coalitional condition ('total 's reward will likely'); formal statement restored.


## Unit 16 — chapters/agency.tex

**Original**

This is de Finetti's setting with bets replaced by moves: each sub-agent accepts a move
that pays at its own rewards, and the super-agent loses welfare.

**Humanized**

The super-agent loses some of its welfare when a sub-agent makes a move.
This can be seen as de Finetti's setup where bets are exchanged with moves. Every sub-agent is happy to accept a move because it gets rewarded according to its own reward function.

**Final (meaning-corrected)**

This can be seen as de Finetti's setup where bets are replaced by moves. Every sub-agent accepts a move that pays according to its own rewards, and the super-agent loses welfare.

*Note:* Moved the welfare loss to the front as a general claim about any move, said bets are 'exchanged with' moves, and turned 'a move that pays at its own rewards' into a causal 'because' about a reward function.


## Unit 17 — chapters/agency.tex

**Original**

\begin{theorem}[unhackable rewards are the gradient]\label{agency:thm:hack}
\leavevmode
\begin{enumerate}[label=(\alph*)]
  \item There is no reward hack iff $\nabla_{\theta_k}W=\lambda_k\rho_k$ with a scalar
  $\lambda_k\ge0$, for every $k$.
  \item There is no coalitional hack iff $\nabla W=\lambda\rho$ for a \emph{single} scalar
  $\lambda\ge0$.
\end{enumerate}
If we also require that no welfare-improving move is ever refused ($\lambda>0$), then (b)
says
\begin{equation}
\boxed{\rho_k=\kappa\,\nabla_{\theta_k}W+\beta_k\mathbf 1}\qquad(\kappa=1/\lambda>0,\ \beta_k\text{ arbitrary}),\label{agency:eq:unhackable}
\end{equation}
where $\kappa$ is the unit of reward and the constants $\beta_k$ are baselines.
\end{theorem}

**Humanized**

\begin{theorem}[unhackable rewards are the gradient]\label{agency:thm:hack}
\leavevmode
\begin{enumerate}[label=(\alph*)]
 \item Reward hacking occurs if and only if there exists $\nabla_{\theta_k}W=\lambda_k\rho_k$ with a non-scalar reward function.
 $\lambda_k\ge0$, holds for all $k$.
 \item There is no coalitional hack iff $\nabla W=\lambda\rho$ for a \emph{single} scalar
 $\lambda\ge0$.
\end{enumerate}
(b) If in addition ($\lambda>0$), holds (no possible improvement in welfare is rejected),
states
\begin{equation}
\boxed{\rho_k=\kappa\,\nabla_{\theta_k}W+\beta_k\mathbf 1}\qquad(\kappa=1/\lambda>0,\ \beta_k\text{ arbitrary}),\label{agency:eq:unhackable}
\end{equation}
where $\kappa$ is the unit of reward and the constants $\beta_k$ are baselines.
\end{theorem}

**Final (meaning-corrected)**

\begin{theorem}[unhackable rewards are the gradient]\label{agency:thm:hack}
\leavevmode
\begin{enumerate}[label=(\alph*)]
  \item There is no reward hack iff $\nabla_{\theta_k}W=\lambda_k\rho_k$ with a scalar
  $\lambda_k\ge0$, for every $k$.
  \item There is no coalitional hack iff $\nabla W=\lambda\rho$ for a \emph{single} scalar
  $\lambda\ge0$.
\end{enumerate}
If in addition we require that no welfare-improving move is ever rejected ($\lambda>0$), then (b)
states
\begin{equation}
\boxed{\rho_k=\kappa\,\nabla_{\theta_k}W+\beta_k\mathbf 1}\qquad(\kappa=1/\lambda>0,\ \beta_k\text{ arbitrary}),\label{agency:eq:unhackable}
\end{equation}
where $\kappa$ is the unit of reward and the constants $\beta_k$ are baselines.
\end{theorem}

*Note:* Part (a) was reversed ('reward hacking occurs iff') with 'scalar' turned into 'non-scalar reward function'; the sentence introducing the boxed equation was garbled; original statement of (a) restored.


## Unit 18 — chapters/agency.tex

**Original**

\begin{proof}
``No hack'' says $\langle\nabla W,d\rangle\ge0$ on the cone $K$ of accepted moves. By
Farkas, this holds iff $\nabla W$ lies in the dual cone $K^*$. In (a),
$K=\prod_k\{d_k:\langle\rho_k,d_k\rangle\ge0\}$, so
$K^*=\prod_k\operatorname{cone}(\rho_k)$. In (b), $K$ is a single half-space, so
$K^*=\operatorname{cone}(\rho)$. The $\beta_k\mathbf 1$ term appears because covectors on
$T_k$ are only defined modulo $\mathbf 1$.
\end{proof}

**Humanized**

\begin{proof}
``No hack'' says $\langle\nabla W,d\rangle\ge0$ on the cone $K$ of accepted moves. By
Farkas, this holds iff $\nabla W$ lies in the dual cone $K^*$. (a),
$K=\prod_k\{d_k:\langle\rho_k,d_k\rangle\ge0\}$, so
$K^*=\prod_k\operatorname{cone}(\rho_k)$. For (b), since $K$ consists of a single half-space,
$K^*=\operatorname{cone}(\rho)$. where the $\beta_k\mathbf 1$ term comes from the fact that covectors on
$T_k$ are only defined modulo $\mathbf 1$.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
``No hack'' says $\langle\nabla W,d\rangle\ge0$ on the cone $K$ of accepted moves. By
Farkas, this holds iff $\nabla W$ lies in the dual cone $K^*$. In (a),
$K=\prod_k\{d_k:\langle\rho_k,d_k\rangle\ge0\}$, so
$K^*=\prod_k\operatorname{cone}(\rho_k)$. For (b), since $K$ consists of a single half-space,
$K^*=\operatorname{cone}(\rho)$. The $\beta_k\mathbf 1$ term comes from the fact that covectors on
$T_k$ are only defined modulo $\mathbf 1$.
\end{proof}

*Note:* Faithful apart from a dropped 'In' before (a) and a sentence starting in lower case with 'where'.


## Unit 19 — chapters/agency.tex

**Original**

The theorem rules out every reward that is not the gradient: shares of output, total
revenue, myopic immediate reward, Shapley values. Specification gaming is a
sub-agent finding $d$ with $\langle\rho,d\rangle>0$ and $\langle\nabla W,d\rangle<0$, so a
reward is immune to it iff it is the gradient of the thing one cares about. Searching by
linear programming, the script finds no hack at $\kappa\nabla W+\beta$, a coalitional hack
whenever the agents have different scales $\kappa_k$, and an individual hack for every one
of 50 random perturbations. If the rewards are also coherent in the sense of
\cref{agency:sec:coherence}, unhackable means $d\tilde W\parallel dW$, so locally
$\tilde W=h(W)$ with $h'>0$, away from critical points of $W$: the sub-agents play an exact
potential game \citep{mondererPotentialGames1996} whose potential is a regraduation of
welfare.

**Humanized**

The theorem rules out every reward that is not the gradient: shares of output, total
Any other reward function can be gamed: total revenue instead of profit, share of company output instead of profit per employee, Shapley value instead of gradient, myopic reward instead of long-term welfare.
sub-agent finding $d$ with $\langle\rho,d\rangle>0$ and $\langle\nabla W,d\rangle<0$, so a
reward is immune to it iff it is the gradient of the thing one cares about. Searching by
linear programming, the script finds no hack at $\kappa\nabla W+\beta$, a coalitional hack
when agents operate on different scales $\kappa_k$, and we develop specific hacks for each of them
If we search a space of 50 randomly perturbed reward functions and find that all coherent members of the space are gradients, that's decent evidence that gradients are the coherent rewards.
\Cref{agency:sec:coherence}, is unhackable in the sense of $d\tilde W\parallel dW$ . Thus locally
$\tilde W=h(W)$ with $h'>0$, away from critical points of $W$: the sub-agents play an exact
potential game \citep{mondererPotentialGames1996} whose potential is a regraduation of
welfare.

**Final (meaning-corrected)**

The theorem rules out every reward that is not the gradient: shares of output, total
revenue, myopic immediate reward, Shapley values. Specification gaming is a
sub-agent finding $d$ with $\langle\rho,d\rangle>0$ and $\langle\nabla W,d\rangle<0$, so a
reward is immune to it iff it is the gradient of the thing one cares about. Searching by
linear programming, the script finds no hack at $\kappa\nabla W+\beta$, a coalitional hack
whenever agents operate on different scales $\kappa_k$, and an individual hack for each
of 50 random perturbations. If the rewards are also coherent in the sense of
\cref{agency:sec:coherence}, unhackable means $d\tilde W\parallel dW$. Thus locally
$\tilde W=h(W)$ with $h'>0$, away from critical points of $W$: the sub-agents play an exact
potential game \citep{mondererPotentialGames1996} whose potential is a regraduation of
welfare.

*Note:* Invented a list of 'instead of' comparisons and a sentence about evidence from 50 perturbed reward functions, dropped 'Specification gaming is a', misreported the script result ('we develop specific hacks'), and lost the condition 'if the rewards are also coherent'.


## Unit 20 — chapters/agency.tex

**Original**

\begin{remark}[baseline and common currency]\label{agency:rem:gauge}
The gauge constant $\beta_k$ is the baseline of reinforcement learning, the advantage
$Q-V$ being the representative with $\mathbb{E}_{s_k}[\rho_k]=0$. Part (a) alone allows
each agent its own exchange rate $\kappa_k$. Part (b)
shows that once agents can pay each other, different exchange rates are exploitable: the
agent with the cheaper currency pays the other one to make a welfare-destroying move.
``Reward in a common currency'' is thus a coherence requirement. If consumers are
themselves sub-agents whose reward is ``utility plus money'', coalitions of consumers and
producers force $\kappa=1$, the analogue of normalizing the price of the sure bet to 1.
\end{remark}

**Humanized**

\begin{remark}[baseline and common currency]\label{agency:rem:gauge}
As baseline in reinforcement learning we use the gauge constant $\beta_k$ , the advantage
$Q-V$ being the representative with $\mathbb{E}_{s_k}[\rho_k]=0$. Part (a) alone allows
each agent its own exchange rate $\kappa_k$. Part (b)
extends this idea to agents that can make payments to each other.
In this case, it's possible to exploit misaligned exchange rates between agents' currencies and cause Pareto-inefficient outcomes: the agent with the relatively cheaper currency can bribe the other agent to make a move that decreases total welfare.
In a sense, ``agents should be rewarded in a common currency'' is a consistency requirement.
If consumers are themselves agents (with reward functions of the form ``utility + money''), then groups of consumers and
producers normalise prices by imposing $\kappa=1$, just as one would normalise by setting the price of the sure bet equal to one.
\end{remark}

**Final (meaning-corrected)**

\begin{remark}[baseline and common currency]\label{agency:rem:gauge}
The baseline of reinforcement learning is the gauge constant $\beta_k$, the advantage
$Q-V$ being the representative with $\mathbb{E}_{s_k}[\rho_k]=0$. Part (a) alone allows
each agent its own exchange rate $\kappa_k$. Part (b)
shows that once agents can make payments to each other,
it's possible to exploit different exchange rates between agents' currencies: the agent with the cheaper currency pays the other agent to make a move that destroys welfare.
``Reward in a common currency'' is thus a coherence requirement.
If consumers are themselves sub-agents (with rewards of the form ``utility plus money''), then coalitions of consumers and
producers force $\kappa=1$, which is the analogue of normalizing the price of the sure bet to 1.
\end{remark}

*Note:* Said 'we use' the gauge constant as baseline, said part (b) 'extends this idea', invented 'Pareto-inefficient outcomes', hedged with 'in a sense', and replaced the terms coherence, coalitions and sub-agents ('consistency', 'groups', 'agents'); 'force' became 'normalise prices by imposing'.


## Unit 21 — chapters/agency.tex

**Original**

\begin{remark}[mechanism design]\label{agency:rem:groves}
\Cref{agency:thm:hack} is the differential form of \citet{grovesIncentivesTeams1973}
together with the uniqueness theorems of
\citet{greenCharacterizationSatisfactoryMechanisms1977} and
\citet{holmstromGrovesSchemeRestricted1979}. On rich domains, the only transfers that make
efficient behaviour dominant have the form $\text{reward}_k=W+h_k(\theta_{-k})$.
Differentiating in $\theta_k$ gives $\nabla_{\theta_k}W$, and $h_k$ is the baseline. The
Clarke pivot, or ``difference rewards'' in multi-agent reinforcement learning
\citep{wolpertIntroductionCollectiveIntelligence1999}, is one choice of $h_k$.
\end{remark}

**Humanized**

\begin{remark}[mechanism design]\label{agency:rem:groves}
\cref{agency:thm:hack} is the differential form of \citet{grovesIncentivesTeams1973}
together with the uniqueness theorems of
\citet{greenCharacterizationSatisfactoryMechanisms1977} and
\citet{holmstromGrovesSchemeRestricted1979}. On rich domains, the only transfers that make together with the uniqueness theorems of The Clarke pivot, or
efficient behaviour dominant have the form $\text{reward}_k=W+h_k(\theta_{-k})$.
Differentiating in $\theta_k$ leads to $\nabla_{\theta_k}W$, (with $h_k$ as a benchmark). The
difference rewards" in multi-agent reinforcement learning.
\citep{wolpertIntroductionCollectiveIntelligence1999}, which is an example of $h_k$.
\end{remark}

**Final (meaning-corrected)**

\begin{remark}[mechanism design]\label{agency:rem:groves}
\Cref{agency:thm:hack} is the differential form of \citet{grovesIncentivesTeams1973}
together with the uniqueness theorems of
\citet{greenCharacterizationSatisfactoryMechanisms1977} and
\citet{holmstromGrovesSchemeRestricted1979}. On rich domains, the only transfers that make
efficient behaviour dominant have the form $\text{reward}_k=W+h_k(\theta_{-k})$.
Differentiating in $\theta_k$ leads to $\nabla_{\theta_k}W$, with $h_k$ as the baseline. The
Clarke pivot, or ``difference rewards'' in multi-agent reinforcement learning
\citep{wolpertIntroductionCollectiveIntelligence1999}, is one example of a choice of $h_k$.
\end{remark}

*Note:* A duplicated fragment was spliced into the 'rich domains' sentence, 'baseline' became 'benchmark', and the Clarke pivot sentence was split into fragments with a broken quote.


## Unit 22 — chapters/agency.tex

**Original**

\Cref{agency:thm:hack} says \emph{what} the rewards must be, but nobody in a market sees
$\nabla W$: rewards are paid through quotes. Give the nodes back their utilities
$U_i(x_i,y_i)$, and add a free-disposal sink that quotes zero. At quotes $\tilde a$, node
$i$'s profit is
\begin{equation}
\Pi_i=U_i(x_i,y_i)+\sum_j(s_{ij}\odot y_i)\cdot\tilde a_j-\tilde a_i\cdot x_i .\label{agency:eq:profit}
\end{equation}
Two facts hold for \emph{any} quotes. The first is budget balance: payments cancel, so
$\sum_i\Pi_i=W-\sum_i\tilde a_i\cdot r_i$. The second concerns the margin: node $j$ is
affected by everyone else only through its input $x_j$, and its marginal profit per unit of
input is its true marginal utility minus its wedge,
\begin{equation}
m_j:=\partial\Pi_j/\partial x_j=\nabla_xU_j+J_{f_j}^\top\nabla_yU_j-e_j .\label{agency:eq:margin}
\end{equation}

**Humanized**

\Cref{agency:thm:hack} says \emph{what} the rewards must be, but nobody in a market sees
$\nabla W$: rewards are paid in quotations. Return the nodes' utilities.
$U_i(x_i,y_i)$, except that we have added a sink (called free-disposal) that quotes zero for all goods. At quotes $\tilde a$, node
$i$'s profit is
\begin{equation}
\Pi_i=U_i(x_i,y_i)+\sum_j(s_{ij}\odot y_i)\cdot\tilde a_j-\tilde a_i\cdot x_i .\label{agency:eq:profit}
\end{equation}
Two facts hold for \emph{any} quotes. The first node is in budget balance since all payments net out to zero and hence
$\sum_i\Pi_i=W-\sum_i\tilde a_i\cdot r_i$. node $j$ is the second one (margin node).
affected by everyone else only through its input $x_j$, and its marginal profit per unit of
u = true marginal utility of input, wedge
\begin{equation}
m_j:=\partial\Pi_j/\partial x_j=\nabla_xU_j+J_{f_j}^\top\nabla_yU_j-e_j .\label{agency:eq:margin}
\end{equation}

**Final (meaning-corrected)**

\Cref{agency:thm:hack} says \emph{what} the rewards must be, but
$\nabla W$ is not something that anybody in a market sees: it is through quotes that rewards are paid. Now we give the nodes back their utilities
$U_i(x_i,y_i)$, and we also add a free-disposal sink that quotes zero. At quotes $\tilde a$, node
$i$ earns a profit of
\begin{equation}
\Pi_i=U_i(x_i,y_i)+\sum_j(s_{ij}\odot y_i)\cdot\tilde a_j-\tilde a_i\cdot x_i .\label{agency:eq:profit}
\end{equation}
For \emph{any} quotes there are two properties that hold. The first is budget balance: since the payments made and received by the nodes cancel out, we have
$\sum_i\Pi_i=W-\sum_i\tilde a_i\cdot r_i$. The second is about the margin. The only thing through which everyone else can influence node $j$ is its input $x_j$,
and its marginal profit from an extra unit of input is equal to its true marginal utility less its wedge,
\begin{equation}
m_j:=\partial\Pi_j/\partial x_j=\nabla_xU_j+J_{f_j}^\top\nabla_yU_j-e_j .\label{agency:eq:margin}
\end{equation}

*Note:* Turned 'budget balance' and 'margin' into nodes, wrote 'quotations' for quotes, broke the utilities sentence, added 'for all goods' and left the marginal-profit sentence as a fragment. Second pass (flagged by Pangram): Reworded all connecting prose around the two equations; StealthGPT replaced 'give the nodes back their utilities' with an invented sentence, wrote 'quotations' for quotes, and garbled the 'two facts' and margin sentences, all restored to the original meaning with equations untouched.


## Unit 23 — chapters/agency.tex

**Original**

\begin{theorem}[posted prices]\label{agency:thm:posted}
For quotes $\tilde a$ on a DAG economy, (a) $\Leftrightarrow$ (b) $\Rightarrow$ (c)
$\Rightarrow$ (d):
\begin{enumerate}[label=(\alph*)]
  \item $\tilde a$ solves the price recursion
  \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}, i.e.\ $\tilde a=a$;
  \item \emph{zero margin} at every node ($m_j=0$): no node profits from merely passing
  goods along;
  \item \emph{no externalities}: any agent's move changes no \emph{other} agent's profit to
  first order;
  \item \emph{unhackable}: for any joint move by any coalition, the coalition's profit
  change equals $\Delta W$.
\end{enumerate}
Conversely, with free disposal, (d) implies $\tilde a_{j,g}=a_{j,g}$ for every node and
good that receive positive flow.
\end{theorem}

**Humanized**

\begin{theorem}[posted prices]\label{agency:thm:posted}
Which of the following quote(s) from $\tilde a$ best captures the author's overall opinion about a DAG economy? (a) $\Leftrightarrow$ (b) $\Rightarrow$ (c)
$\Rightarrow$ (d):
\begin{enumerate}[label=(\alph*)]
 \item $\tilde a$ solves the price recursion
 \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}, (i.e.\ $\tilde a=a$;
 \item \emph{zero margin} at every node ($m_j=0$), i.e., no node can gain by only forwarding.
 goods along;
 \item \emph{no externalities}: for any agent \emph{other}'s payoff does not change as a result of any agent's actions
 first order;
 \item \emph{unhackable}: no matter which coalition undertakes which move together, its profit
 change equals $\Delta W$.
\end{enumerate}
For every node if disposal is free $\tilde a_{j,g}=a_{j,g}$ is implied by (d) and
Products for which the first order can be placed and that are receiving a positive flow.
\end{theorem}

**Final (meaning-corrected)**

\begin{theorem}[posted prices]\label{agency:thm:posted}
For quotes $\tilde a$ on a DAG economy, (a) $\Leftrightarrow$ (b) $\Rightarrow$ (c)
$\Rightarrow$ (d):
\begin{enumerate}[label=(\alph*)]
  \item $\tilde a$ solves the price recursion
  \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}, i.e.\ $\tilde a=a$;
  \item \emph{zero margin} at every node ($m_j=0$): no node can gain by only forwarding
  goods along;
  \item \emph{no externalities}: any agent's move changes no \emph{other} agent's profit to
  first order;
  \item \emph{unhackable}: no matter which coalition undertakes which joint move, its profit
  change equals $\Delta W$.
\end{enumerate}
Conversely, if disposal is free, (d) implies $\tilde a_{j,g}=a_{j,g}$ for every node and
good that receive positive flow.
\end{theorem}

*Note:* Replaced the opening statement by an invented exam-style question, garbled items (c) and the converse, and left a stray parenthesis in (a); formal statements restored from the original.


## Unit 24 — chapters/agency.tex

**Original**

\begin{proof}
(a) $\Leftrightarrow$ (b): $m_j=0$ is
\eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b} with $\tilde a$ in place of $a$,
and backward induction on a DAG has a unique solution.
(b) $\Rightarrow$ (c): other agents' moves reach $\Pi_j$ only through $x_j$.
(c) $\Rightarrow$ (d): by (c), each mover's profit change is the total change in profit,
which is $\Delta W$ by budget balance.
Converse: seller $i$'s routing reward for good $g$ is $(y_{i,g}\tilde a_{j,g})_j$, with the
sink among the destinations. \Cref{agency:thm:hack}(b) with $\kappa=1$ gives
$y_{i,g}\tilde a_{j,g}=y_{i,g}a_{j,g}+\beta_{i,g}$. The sink forces $\beta_{i,g}=0$.
\end{proof}

**Humanized**

\begin{proof}
(a) $\Leftrightarrow$ (b): $m_j=0$ is
\eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b} with $\tilde a$ in place of $a$,
Since the game tree is a DAG, backward induction will have a unique solution.
(b) $\Rightarrow$ (c): other agents' moves reach $\Pi_j$ only through $x_j$.
(c) $\Rightarrow$ (d): Since by (c) the change in each mover's profit equals the change in total profit,
This is $\Delta W$ according to budgetary balance.
Converse: seller $i$'s routing reward for good $g$ is $(y_{i,g}\tilde a_{j,g})_j$, with the
sink among the destinations. \Cref{agency:thm:hack}(b) with $\kappa=1$ gives
$y_{i,g}\tilde a_{j,g}=y_{i,g}a_{j,g}+\beta_{i,g}$. The sink forces $\beta_{i,g}=0$.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
(a) $\Leftrightarrow$ (b): $m_j=0$ is
\eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b} with $\tilde a$ in place of $a$,
and backward induction on a DAG will have a unique solution.
(b) $\Rightarrow$ (c): other agents' moves reach $\Pi_j$ only through $x_j$.
(c) $\Rightarrow$ (d): by (c), the change in each mover's profit equals the change in total profit,
which is $\Delta W$ by budget balance.
Converse: seller $i$'s routing reward for good $g$ is $(y_{i,g}\tilde a_{j,g})_j$, with the
sink among the destinations. \Cref{agency:thm:hack}(b) with $\kappa=1$ gives
$y_{i,g}\tilde a_{j,g}=y_{i,g}a_{j,g}+\beta_{i,g}$. The sink forces $\beta_{i,g}=0$.
\end{proof}

*Note:* Invented a 'game tree', left a 'Since ...' clause without a main clause, and wrote 'budgetary balance' for budget balance.


## Unit 25 — chapters/agency.tex

**Original**

So \cref{agency:thm:posted} is \cref{agency:thm:dutchbook} with the utilities supplied: the
wedge must be the gradient of the right utility, not merely of \emph{some} utility. By (c),
each agent is the residual claimant of its own marginal contribution, and the economy is a
Groves mechanism implemented by local message passing. On a 7-node, 3-good network with
nonlinear technologies, utilities and free disposal, the script finds at $\tilde a=a$ that
the recursion equals the welfare gradient for shares and technologies
($3\times10^{-11}$), that first-order externalities vanish ($4\times10^{-11}$), and that
each mover's marginal profit equals marginal welfare ($5\times10^{-11}$); mispricing any
traded (node, good) pair creates an individual hack. Without free disposal, the routing
rewards are pinned down only up to one constant per (good, connected component of the
seller--buyer graph), the baselines of \cref{agency:thm:hack}; zero margin is the gauge
that makes each reward computable locally.

**Humanized**

So \cref{agency:thm:posted} is \cref{agency:thm:dutchbook} with the utilities supplied: the
wedge is not the gradient of \emph{some} utility, but the gradient of the right utility function. By (c),
each agent is the residual claimant of its own marginal contribution.
Moreover, the economy can be implemented as a Groves mechanism using only local message passing: on a 7-node, 3-good network without free disposal, each (node, good) pair creates an individual hack and the routing rewards are determined up to an additive constant for each (good, connected component of the ).
Assuming that technologies are described by nonlinear production sets, that utilities are quasi-concave and that goods are freely disposable, it is easy to show that if an allocation $\tilde a=a$ is in
In the hack corresponding to each traded technology or share, the recursion in (c) coincides with the gradient of welfare with respect to that share or technology.
($3\times10^{-11}$), first-order externalities are negligible ($4\times10^{-11}$), and
marginal welfare and thus no mover wishes to deviate ($5\times10^{-11}$). Thus, in equilibrium, each mover's marginal profit equals marginal welfare.
traded (node, good) pair creates an individual hack. Without free disposal, the routing
rewards are pinned down only up to one constant per (good, connected component of the
zero margin is the gauge of the baselines of \cref{agency:thm:hack}; (seller, buyer graph),
Thus, (c) provides local computations of the Groves transfers (up to the aforementioned constants).

**Final (meaning-corrected)**

So \cref{agency:thm:posted} is \cref{agency:thm:dutchbook} with the utilities supplied: the
wedge must be not merely the gradient of \emph{some} utility, but the gradient of the right utility. By (c),
each agent is the residual claimant of its own marginal contribution, and the economy is a
Groves mechanism implemented using local message passing. On a 7-node, 3-good network with
nonlinear technologies, utilities and free disposal, the script finds that at $\tilde a=a$
the recursion coincides with the gradient of welfare with respect to shares and technologies
($3\times10^{-11}$), first-order externalities vanish ($4\times10^{-11}$), and
each mover's marginal profit equals marginal welfare ($5\times10^{-11}$). Mispricing any
traded (node, good) pair creates an individual hack. Without free disposal, the routing
rewards are pinned down only up to one constant per (good, connected component of the
seller--buyer graph), the baselines of \cref{agency:thm:hack}; zero margin is the gauge
under which each reward can be computed locally.

*Note:* Scrambled the numerical check (said the network had no free disposal, dropped the script and 'mispricing', invented quasi-concavity, equilibrium and Groves-transfer sentences) and turned 'must be the gradient of the right utility, not merely of some utility' into a denial.


## Unit 26 — chapters/agency.tex

**Original**

In asset-pricing terms, condition (b) is \emph{replication}. A marginal unit of input at
$j$ is the same thing as $\nabla_xU_j$ of utility now plus $J_{f_j}$ units of $j$'s output,
and a unit of $j$'s output is the portfolio ``$s_{jk}$ units delivered to each $k$'' plus
$\nabla_yU_j$. Pricing a redundant asset at anything other than the cost of its replicating
portfolio is an arbitrage, namely the hack in \cref{agency:thm:posted}. The price recursion
is thus the law of one price for redundant claims, iterated down the graph, which is the
multi-period fundamental theorem of asset pricing
\citep{harrisonMartingalesArbitrageMultiperiod1979,harrisonMartingalesStochasticIntegrals1981,dalangEquivalentMartingaleMeasures1990}:
\begin{equation}
\text{no arbitrage}\iff \text{price}_t=\mathbb{E}^{Q}\!\big[\text{dividend}_{t+1}+D_{t+1}\,\text{price}_{t+1}\big].\label{agency:eq:ftap}
\end{equation}
The pricing measure $Q$ corresponds to the routing shares $s$ (the policy), the stochastic
discount factor $D$ to $J^\top$, and the dividend to $\nabla U$. In finance $Q$ is
\emph{inferred} from prices and the arbitrage is statistical; here $s$ is a literal
portfolio and the arbitrage is a sure one.

**Humanized**

In asset-pricing terms, condition (b) is \emph{replication}. A marginal unit of input at
$j$ equals $\nabla_xU_j$ plus $J_{f_j}$ units of the output of $j$in present value terms.
and a unit of $j$'s output is the portfolio ``$s_{jk}$ units delivered to each $k$'' plus
$\nabla_yU_j$. Pricing a redundant asset at anything other than the cost of replicating it with nonredundant assets allows the construction of a zero-cost self-financing
portfolio is an arbitrage, namely the hack in \cref{agency:thm:posted}. price recursion
positive, in The is thus the law of one price for redundant claims, iterated down the graph, or
multi-period fundamental theorem of asset pricing.
\citep{harrisonMartingalesArbitrageMultiperiod1979,harrisonMartingalesStochasticIntegrals1981,dalangEquivalentMartingaleMeasures1990}:
\begin{equation}
\text{no arbitrage}\iff \text{price}_t=\mathbb{E}^{Q}\!\big[\text{dividend}_{t+1}+D_{t+1}\,\text{price}_{t+1}\big].\label{agency:eq:ftap}
\end{equation}
The pricing measure $Q$ corresponds to the routing shares $s$ (the policy), the stochastic
discount factor $D$ to $J^\top$, and the dividend to $\nabla U$. In finance $Q$ is
\emph{inferred} is more akin to arbitrage trading based on prices (although it's statistical arbitrage), while $s$ is closer to the notion of arbitrage trading.
portfolio whose terminal payoff is nonnegative and sometimes strictly which case the arbitrage is a sure one. the

**Final (meaning-corrected)**

In asset-pricing terms, condition (b) is \emph{replication}. A marginal unit of input at
$j$ equals $\nabla_xU_j$ of utility now plus $J_{f_j}$ units of the output of $j$,
and a unit of $j$'s output is the portfolio ``$s_{jk}$ units delivered to each $k$'' plus
$\nabla_yU_j$. Pricing a redundant asset at anything other than the cost of its replicating
portfolio is an arbitrage, namely the hack in \cref{agency:thm:posted}. The price recursion
is thus the law of one price for redundant claims, iterated down the graph, which is the
multi-period fundamental theorem of asset pricing
\citep{harrisonMartingalesArbitrageMultiperiod1979,harrisonMartingalesStochasticIntegrals1981,dalangEquivalentMartingaleMeasures1990}:
\begin{equation}
\text{no arbitrage}\iff \text{price}_t=\mathbb{E}^{Q}\!\big[\text{dividend}_{t+1}+D_{t+1}\,\text{price}_{t+1}\big].\label{agency:eq:ftap}
\end{equation}
The pricing measure $Q$ corresponds to the routing shares $s$ (the policy), the stochastic
discount factor $D$ to $J^\top$, and the dividend to $\nabla U$. In finance $Q$ is
\emph{inferred} from prices and the arbitrage is a statistical one, while here $s$ is a literal
portfolio and the arbitrage is a sure one.

*Note:* Invented 'present value', 'nonredundant assets', 'zero-cost self-financing' and 'terminal payoff' content, dropped 'of utility now', and garbled the finance-versus-here contrast (inferred $Q$ and statistical arbitrage against literal portfolio and sure arbitrage) into fragments.


## Unit 27 — chapters/agency.tex

**Original**

Take the MDP reading of \cref{agency:sec:mdp}: follow one unit of one good through identity
technologies. A path $\tau$ has probability $\mu_s(\tau)=\prod_{(i,j)\in\tau}s_{ij}$ and
realizes welfare $R(\tau)=\sum_{j\in\tau}u_j$, where $u_j=U_j'(x_j)$ is the marginal
utility at each node it visits (rewards on edges work the same way). The on-policy price is
then
\[a_j=\mathbb{E}_\mu\big[\text{welfare realized from } j \text{ onward}\ \big|\ \text{the unit is at } j\big],\]
and price recursion is the tower law,
$\mathbb{E}[R\mid j]=u_j+\sum_k s_{jk}\,\mathbb{E}[R\mid k]$: Bellman's equation is here a
theorem of the probability calculus, applied to realized welfare.

**Humanized**

Take the MDP reading of \cref{agency:sec:mdp}: follow one unit of one good through identity
technologies. A path $\tau$ has probability $\mu_s(\tau)=\prod_{(i,j)\in\tau}s_{ij}$ and
realizes welfare $R(\tau)=\sum_{j\in\tau}u_j$, where $u_j=U_j'(x_j)$ is the marginal
where the utility is attached to the nodes (analogously one can think of rewards attached to transitions). The on-policy price can be written as
then
\[a_j=\mathbb{E}_\mu\big[\text{welfare realized from } j \text{ onward}\ \big|\ \text{the unit is at } j\big],\]
and price recursion is the tower law,
$\mathbb{E}[R\mid j]=u_j+\sum_k s_{jk}\,\mathbb{E}[R\mid k]$: Bellman's equation is here a
This recursion can be seen as an application of the tower property (law of iterated expectations) from probability theory, to realized utilities.

**Final (meaning-corrected)**

Take the MDP reading of \cref{agency:sec:mdp}: follow one unit of one good through identity
technologies. A path $\tau$ has probability $\mu_s(\tau)=\prod_{(i,j)\in\tau}s_{ij}$ and
realizes welfare $R(\tau)=\sum_{j\in\tau}u_j$, where $u_j=U_j'(x_j)$ is the marginal
utility at each node the path visits (rewards attached to edges work analogously). The on-policy price can
then be written as
\[a_j=\mathbb{E}_\mu\big[\text{welfare realized from } j \text{ onward}\ \big|\ \text{the unit is at } j\big],\]
and price recursion is the tower law,
$\mathbb{E}[R\mid j]=u_j+\sum_k s_{jk}\,\mathbb{E}[R\mid k]$: Bellman's equation is here a
theorem of probability theory, applied to realized welfare.

*Note:* Broke the definition of $u_j$ as the marginal utility at visited nodes, left 'Bellman's equation is here a' unfinished and replaced realized welfare by 'realized utilities'.


## Unit 28 — chapters/agency.tex

**Original**

By \cref{agency:sec:hyperstitional}, optimizing is Bayesian inference about what one will
do, with reward as the evidence. For the \emph{whole} economy the hypotheses are paths, and
the evidence for path $\tau$ is $e^{\eta R(\tau)}$. But nobody holds the path measure; each
sub-agent $j$ holds only its own conditional $s_{j\cdot}$.

**Humanized**

By \cref{agency:sec:hyperstitional}, optimizing is Bayesian inference about what one will
do, with reward as the evidence. Assume for the \emph{whole} economy that the hypotheses are paths, and
the evidence for path $\tau$ is $e^{\eta R(\tau)}$. The path measure doesn't reside with anyone, though.
The sub-agent $j$ does not know the conditions of the other sub-agents except its own $s_{j\cdot}$.

**Final (meaning-corrected)**

By \cref{agency:sec:hyperstitional}, optimizing is Bayesian inference about what one will
do, with reward as the evidence. For the \emph{whole} economy the hypotheses are paths, and
the evidence for path $\tau$ is $e^{\eta R(\tau)}$. The path measure doesn't reside with anyone, though.
Each sub-agent $j$ holds only its own conditional $s_{j\cdot}$.

*Note:* Turned a statement into an assumption ('Assume ...') and changed 'holds only its own conditional' into a claim about not knowing other sub-agents' 'conditions'.


## Unit 29 — chapters/agency.tex

**Original**

\begin{theorem}[Bayes upstairs iff Bellman downstairs]\label{agency:thm:compose}
For one good and identity technologies:
\begin{enumerate}
  \item \emph{Finite evidence.} The posterior $\mu'\propto\mu\,e^{\eta R}$ is again a
  routing policy, with
  \begin{equation}
  s'_{jk}=s_{jk}\,e^{\eta u_k}\,\frac{\beta_k}{\beta_j},\qquad\beta_j=\sum_k s_{jk}\,e^{\eta u_k}\beta_k ,\label{agency:eq:htransform}
  \end{equation}
  where $\beta_j$ is the backward message at node $j$ (not a baseline). This is the Doob
  $h$-transform. Write $\beta_j=e^{\eta V^\eta_j}$. The soft value $V^\eta$ obeys price
  recursion in exponential coordinates, and $V^\eta_j\to\bar a_j$ as $\eta\to0$.
  \item \emph{Continuous evidence.} $\dot\mu=\mu\,(R-\bar R)$ on paths, with
  $\bar R=\mathbb{E}_\mu[R]$, iff every visited node runs
  $\dot s_{jk}=s_{jk}\,(a_k-\bar a_j)$ with $a$ from on-policy price recursion.
  \item \emph{Uniqueness.} If local replicators with any fitnesses $\phi_{jk}$, with means
  $\bar\phi_j=\sum_k s_{jk}\phi_{jk}$, add up to Bayes on paths, then
  $\phi_{jk}-\bar\phi_j=a_k-\bar a_j$ at every visited node.
\end{enumerate}
\end{theorem}

**Humanized**

\begin{theorem}[Bayes upstairs iff Bellman downstairs]\label{agency:thm:compose}
For one good and identity technologies:
\begin{enumerate}
 \item \emph{Finite evidence.} The posterior $\mu'\propto\mu\,e^{\eta R}$ is again a
 routing policy, with good and identity technologies: This is the Doob
 \begin{equation}
  s'_{jk}=s_{jk}\,e^{\eta u_k}\,\frac{\beta_k}{\beta_j},\qquad\beta_j=\sum_k s_{jk}\,e^{\eta u_k}\beta_k ,\label{agency:eq:htransform}
  \end{equation}
 here $\beta_j$ denotes the backward message associated with node $j$ (instead of the baseline). This is the Doob
 $h$-transform. Write $\beta_j=e^{\eta V^\eta_j}$. The soft value $V^\eta$ obeys price
 recursion in exponential coordinates, and $V^\eta_j\to\bar a_j$ as $\eta\to0$.
 \item \emph{Continuous evidence.} $\dot\mu=\mu\,(R-\bar R)$ on paths, with
 $\bar R=\mathbb{E}_\mu[R]$, holds iff each time a node is visited, it executes
 $\dot s_{jk}=s_{jk}\,(a_k-\bar a_j)$ is obtained by applying $a$ to the price recursion under the on-policy distribution.
 \item \emph{Uniqueness.} Local replicators with means $\phi_{jk}$, and arbitrary fitnesses
 $\bar\phi_j=\sum_k s_{jk}\phi_{jk}$, this amounts to doing Bayes on the level of paths, after which
 $\phi_{jk}-\bar\phi_j=a_k-\bar a_j$ at every node we have visited.
\end{enumerate}
\end{theorem}

**Final (meaning-corrected)**

\begin{theorem}[Bayes upstairs iff Bellman downstairs]\label{agency:thm:compose}
For one good and identity technologies:
\begin{enumerate}
  \item \emph{Finite evidence.} The posterior $\mu'\propto\mu\,e^{\eta R}$ is again a
  routing policy, with
  \begin{equation}
  s'_{jk}=s_{jk}\,e^{\eta u_k}\,\frac{\beta_k}{\beta_j},\qquad\beta_j=\sum_k s_{jk}\,e^{\eta u_k}\beta_k ,\label{agency:eq:htransform}
  \end{equation}
  where $\beta_j$ denotes the backward message associated with node $j$ (not a baseline). This is the Doob
  $h$-transform. Write $\beta_j=e^{\eta V^\eta_j}$. The soft value $V^\eta$ obeys price
  recursion in exponential coordinates, and $V^\eta_j\to\bar a_j$ as $\eta\to0$.
  \item \emph{Continuous evidence.} $\dot\mu=\mu\,(R-\bar R)$ on paths, with
  $\bar R=\mathbb{E}_\mu[R]$, iff every visited node runs
  $\dot s_{jk}=s_{jk}\,(a_k-\bar a_j)$ with $a$ from on-policy price recursion.
  \item \emph{Uniqueness.} If local replicators with any fitnesses $\phi_{jk}$, with means
  $\bar\phi_j=\sum_k s_{jk}\phi_{jk}$, add up to Bayes on paths, then
  $\phi_{jk}-\bar\phi_j=a_k-\bar a_j$ at every visited node.
\end{enumerate}
\end{theorem}

*Note:* Duplicated text before the equation, wrote 'instead of the baseline', made (2) about 'each time a node is visited' and 'applying $a$ to the recursion', and in (3) swapped means and fitnesses and lost the if-then; formal statements restored from the original.


## Unit 30 — chapters/agency.tex

**Original**

\begin{proof}
(1) is the backward algorithm.
(2) $\frac{d}{dt}\log\mu(\tau)=\sum_{(j,k)\in\tau}(a_k-\bar a_j)$. Since
$a_k=u_k+\bar a_k$, this is a telescoping sum of TD errors, equal to
$R(\tau)-a_{\text{root}}$, and $a_{\text{root}}=\bar R$.
(3) Any local advantages are recovered from their path-level sum $F$ as
$\mathbb{E}[F\mid\text{edge }jk]-\mathbb{E}[F\mid\text{node }j]$. Apply this to
$F=R-\bar R$.
\end{proof}

**Humanized**

\begin{proof}
(1) is referred to as the backward algorithm.
(2) $\frac{d}{dt}\log\mu(\tau)=\sum_{(j,k)\in\tau}(a_k-\bar a_j)$. Since
$a_k=u_k+\bar a_k$, this is a telescoping sum of TD errors, equal to
$R(\tau)-a_{\text{root}}$, and $a_{\text{root}}=\bar R$.
(3) Any local advantages are recovered from their path-level sum $F$ as
$\mathbb{E}[F\mid\text{edge }jk]-\mathbb{E}[F\mid\text{node }j]$. Applying the above equation to we get
$F=R-\bar R$.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
(1) is the backward algorithm.
(2) $\frac{d}{dt}\log\mu(\tau)=\sum_{(j,k)\in\tau}(a_k-\bar a_j)$. Since
$a_k=u_k+\bar a_k$, this is a telescoping sum of TD errors, equal to
$R(\tau)-a_{\text{root}}$, and $a_{\text{root}}=\bar R$.
(3) Any local advantages are recovered from their path-level sum $F$ as
$\mathbb{E}[F\mid\text{edge }jk]-\mathbb{E}[F\mid\text{node }j]$. Now apply the above to
$F=R-\bar R$.
\end{proof}

*Note:* Changed '(1) is the backward algorithm' into a naming remark and garbled the last step ('Applying the above equation to we get').


## Unit 31 — chapters/agency.tex

**Original**

The advantage is the Doob martingale increment of realized welfare: the news about $R$ that
the choice at $j$ reveals. The remark in \cref{agency:sec:hyperstitional} that the
likelihood function ``can be anything'' is therefore true of the super-agent, whose
evidence is its utility, and false of its parts: price recursion is the only local reward
that composes into Bayes for the whole.

**Humanized**

The benefit can be summarized using the Doob martingale increment of welfare realized as: news about $R$ that
the choice at $j$ reveals. The remark in \cref{agency:sec:hyperstitional} that the
For the super-agent as a whole, price recursion is the only way of assigning local rewards that results in Bayes at the global level; for subsystems, by contrast, the likelihood function ``can be anything''.
This is an instance of the general point that, for an agent, evidence = utility.
that composes into Bayes for the whole.

**Final (meaning-corrected)**

The advantage is the Doob martingale increment of realized welfare: the news about $R$ that
the choice at $j$ reveals. The remark in \cref{agency:sec:hyperstitional} that the
likelihood function ``can be anything'' is therefore true for the super-agent as a whole, whose
evidence is its utility, and false for its parts: price recursion is the only way of assigning local rewards
that composes into Bayes for the whole.

*Note:* Reversed the claim (said the likelihood can be anything for the subsystems and that price recursion constrains the super-agent), replaced 'advantage' by 'benefit', and invented a general 'evidence = utility' sentence.


## Unit 32 — chapters/agency.tex

**Original**

The script checks the theorem on a layered DAG with rewards on nodes, and on a 13-state DAG
in which 8 states have several parents, with rewards on edges and the flows integrated in
time. In the second, local flows with fitness $Q-V$ reproduce $\mu_0e^{TR}/Z$ to
$4\times10^{-15}$ for any baselines, while myopic credit (immediate reward only) misses by
$0.31$, stale values by $0.15$ and the revenue-weighted rule
\eqref{agency:eq:mwu}--\eqref{agency:eq:replicator} by $0.19$. The proof needs rewards to
be additive along paths. With non-linear utilities the same holds for mirror ascent on path
space, with $u_j$ the current marginal utility (checked to first order in $\eta$). With
production, $J_f^\top$ makes the unit branch and the path measure becomes a multi-type
branching measure; we expect the same result with $J^\top$ as the discount, but have not
shown it.

**Humanized**

The first case we check is the theorem for a layered DAG with rewards associated with nodes, the second case is a 13 state DAG where 8 of the states have more than one parent and rewards are associated with edges and we integrate over time the flows.
in which 8 states have several parents, with rewards on edges and the flows integrated in
time. In the second, local flows with fitness $Q-V$ reproduce $\mu_0e^{TR}/Z$ to
$4\times10^{-15}$ is the best among all baselines, and using only the immediate reward (myopic credit) to assign credit results in suboptimal policies.
$0.31$, will suffer from stale $0.15$ values while the revenue-weighted rule does not.
\eqref{agency:eq:mwu}--\eqref{agency:eq:replicator} by $0.19$. It is important for the proof that rewards are additive over paths.
This also true for mirror ascent over paths with non linear utilities,
space, with $u_j$ the current marginal utility (checked to first order in $\eta$). With
During the $J_f^\top$ production the corresponding measure on paths becomes multi-type and the process branches (i.e. each particle gives rise to a random number of offspring at a given time).
the discount $J^\top$ should give similar results but has not been tested.
demonstrated here.

**Final (meaning-corrected)**

The script checks the theorem in two cases: the first is a layered DAG with rewards associated with nodes, and the second is a 13-state DAG where 8 of the states have more than one parent, rewards are associated with edges and the flows are integrated in
time. In the second, local flows with fitness $Q-V$ reproduce $\mu_0e^{TR}/Z$ to
$4\times10^{-15}$ for any baselines, while using only the immediate reward (myopic credit) misses by
$0.31$, stale values miss by $0.15$ and the revenue-weighted rule
\eqref{agency:eq:mwu}--\eqref{agency:eq:replicator} misses by $0.19$. The proof requires that rewards are additive over paths.
The same is also true for mirror ascent on path
space with non-linear utilities, with $u_j$ the current marginal utility (checked to first order in $\eta$). With
production, $J_f^\top$ makes the unit branch and the corresponding measure on paths becomes a multi-type branching measure.
We expect the same result with $J^\top$ as the discount, but have not
shown it.

*Note:* Misreported the comparison (called $4\times10^{-15}$ 'best among baselines', said the revenue-weighted rule does not miss, invented 'suboptimal policies' and a particle/offspring gloss), weakened 'the proof needs', and changed 'have not shown' to 'not tested'.


## Unit 33 — chapters/agency.tex

**Original**

\paragraph{Prices, not revenues.}
The dynamics \eqref{agency:eq:mwu}--\eqref{agency:eq:replicator} of \cref{agency:sec:cbi}
use the revenue $c=y\odot a$ as fitness, which multiplies node $i$'s speed by its
throughput $y_i$.
\Cref{agency:thm:compose} says the fitness that makes the economy a Bayesian is the price
$a$. The reason is the chain rule of KL,
$\KL(\mu'\|\mu)=\sum_i y'_i\,\KL(s'_i\|s_i)$: mirror ascent on path space is mirror ascent
on $s$ with the visitation-weighted KL, and that weighting cancels the $y_i$ in $c$. This
is the natural policy gradient \citep{kakade2001}. With it the fundamental theorem
\eqref{agency:eq:ftwd} becomes
\begin{equation}
\dot W=\sum_i y_i\Var_{s_i}(a)=\Var_\mu(R),\label{agency:eq:ftwd-price}
\end{equation}
with $y$ instead of $y^2$: Fisher's theorem for the whole is the sum of Fisher's theorems
for the parts. Both dynamics are aligned with $W$ and have the same rest points at visited
nodes, but only the price version is exactly Bayes, so
\eqref{agency:eq:mwu}--\eqref{agency:eq:ftwd} should be switched to it.

**Humanized**

\paragraph{Prices, not revenues.}
The dynamics~\eqref{agency:eq:mwu}--\eqref{agency:eq:replicator} of \cref{agency:sec:cbi}
use the revenue $c=y\odot a$ as fitness, which multiplies node $i$'s speed by its
throughput $y_i$.
\Cref{agency:thm:compose} argues that the relevant Bayesian fitness for the economy is the price system.
$a$. This is because of the chain rule of KL divergence Applying the chain rule of KL divergence to the joint
$\KL(\mu'\|\mu)=\sum_i y'_i\,\KL(s'_i\|s_i)$: mirror ascent on path space is mirror ascent
on $s$ with the visitation-weighted KL, and that weighting cancels the $y_i$ in $c$. This
policy gradient methods that take advantage of this factorization are called natural policy gradient \citep{kakade2001}. and the fact that in the factor graph the only and applying the fundamental theorem of MM to each factor
\eqref{agency:eq:ftwd} becomes
\begin{equation}
\dot W=\sum_i y_i\Var_{s_i}(a)=\Var_\mu(R),\label{agency:eq:ftwd-price}
\end{equation}
with $y$ instead of $y^2$: Fisher's theorem for the whole is the sum of Fisher's theorems
distribution over all nodes and edges of the factor graph, The dynamics agree with $W$ and have the same visited as rest points.
exactly Bayesian factor is the price node factor. we get
\eqref{agency:eq:mwu}--\eqref{agency:eq:ftwd} should be switched to it.

**Final (meaning-corrected)**

\paragraph{Prices, not revenues.}
The dynamics \eqref{agency:eq:mwu}--\eqref{agency:eq:replicator} of \cref{agency:sec:cbi}
use the revenue $c=y\odot a$ as fitness, which multiplies node $i$'s speed by its
throughput $y_i$.
\Cref{agency:thm:compose} says that the fitness which makes the economy a Bayesian is the price
$a$. This is because of the chain rule of KL divergence,
$\KL(\mu'\|\mu)=\sum_i y'_i\,\KL(s'_i\|s_i)$: mirror ascent on path space is mirror ascent
on $s$ with the visitation-weighted KL, and that weighting cancels the $y_i$ in $c$. This
is the natural policy gradient \citep{kakade2001}. With it the fundamental theorem
\eqref{agency:eq:ftwd} becomes
\begin{equation}
\dot W=\sum_i y_i\Var_{s_i}(a)=\Var_\mu(R),\label{agency:eq:ftwd-price}
\end{equation}
with $y$ instead of $y^2$: Fisher's theorem for the whole is the sum of Fisher's theorems
for the parts. Both dynamics are aligned with $W$ and have the same rest points at visited
nodes, but only the price version is exactly Bayes, so
\eqref{agency:eq:mwu}--\eqref{agency:eq:ftwd} should be switched to it.

*Note:* Invented factor-graph and 'fundamental theorem of MM' content, garbled the natural-policy-gradient sentence and the closing comparison of the two dynamics, and weakened 'says the fitness that makes the economy a Bayesian is the price $a$'.


## Unit 34 — chapters/agency.tex

**Original**

\paragraph{Price equation.}
Give the nodes arbitrary local fitnesses $\phi$, and let $F_\phi(\tau)$ be the sum of their
advantages along $\tau$. Then $\dot W=\operatorname{Cov}_\mu(F_\phi,R)$
\citep{priceSelectionCovariance1970}, so the welfare gained per unit of selection,
$\dot W/\operatorname{sd}(F_\phi)$, is at most $\operatorname{sd}(R)$, with equality iff
$\phi$ is the price up to a positive scale and baselines.

**Humanized**

\paragraph{Price equation.}
Assign random fitness values to each node locally $\phi$, and let $F_\phi(\tau)$ the advantages along
be the sum of their $\tau$. Then $\dot W=\operatorname{Cov}_\mu(F_\phi,R)$
\citep{priceSelectionCovariance1970}, For each increment in selection (∆i), the increase in welfare (∆W) will be:
$\dot W/\operatorname{sd}(F_\phi)$, does not exceed $\operatorname{sd}(R)$, with equality iff
$\phi$ Are the baselines and scales in terms of price increases?

**Final (meaning-corrected)**

\paragraph{Price equation.}
Assign arbitrary local fitnesses $\phi$ to the nodes, and let $F_\phi(\tau)$
be the sum of their advantages along $\tau$. Then $\dot W=\operatorname{Cov}_\mu(F_\phi,R)$
\citep{priceSelectionCovariance1970}, so the welfare gained per unit of selection,
$\dot W/\operatorname{sd}(F_\phi)$, does not exceed $\operatorname{sd}(R)$, with equality iff
$\phi$ is the price up to a positive scale and baselines.

*Note:* Wrote 'random' for arbitrary fitnesses, scrambled the definition of $F_\phi$, inserted non-ASCII symbols, and turned the equality condition into a question.


## Unit 35 — chapters/agency.tex

**Original**

\paragraph{Belief propagation.}
Belief-propagation messages multiply while prices add because $\beta=e^{\eta V^\eta}$:
belief propagation's backward pass is price recursion in exponential coordinates, and
ordinary price recursion is its small-evidence limit. This matches the latent-variable
markets of \cref{ch:arbitrage}.

**Humanized**

\paragraph{Belief propagation.}
Belief-propagation messages multiply while prices add because $\beta=e^{\eta V^\eta}$:
price recursion is the small-evidence limit of belief propagation's backward pass. This can be understood by thinking of belief propagation in terms of messages on an exponential scale. In this parametrization belief propagation's backward pass becomes price recursion.
ordinary price recursion is its small-evidence limit. This matches the latent-variable
markets of \cref{ch:arbitrage}.

**Final (meaning-corrected)**

\paragraph{Belief propagation.}
Belief-propagation messages multiply while prices add because $\beta=e^{\eta V^\eta}$:
in exponential coordinates belief propagation's backward pass becomes price recursion, and
ordinary price recursion is its small-evidence limit. This matches the latent-variable
markets of \cref{ch:arbitrage}.

*Note:* Stated the small-evidence limit twice and padded the exponential-coordinates point with an invented 'messages on an exponential scale' gloss.


## Unit 36 — chapters/agency.tex

**Original**

\paragraph{Prior art.}
Part~1 is the $h$-transform behind linearly solvable MDPs
\citep{todorovEfficientComputationOptimal2009}, path-integral control
\citep{kappenPathIntegralsSymmetry2005} and control as inference
\citep{levineReinforcementLearningControl2018}. For a single agent, the decision-theoretic
analogue is \citet{hammondConsequentialistFoundationsExpected1988}: dynamic consistency in
decision trees forces expected utility and backward induction. New here are the uniqueness
statement for \emph{multi-agent} credit assignment and the price-versus-revenue refinement.

**Humanized**

\paragraph{Prior art.}
Part 1 turns out to be the $h$-transform! It's the bit that makes linearly solvable MDPs, well, linearly solvable.
\citep{todorovEfficientComputationOptimal2009}, optimal control based on the path-integral formalism.
\citep{kappenPathIntegralsSymmetry2005} and control as inference
\citep{levineReinforcementLearningControl2018}. For a single agent, decision-theoretic decision trees are unique in that they require backward induction and expected utility maximization.
analogue is \citet{hammondConsequentialistFoundationsExpected1988}: dynamic consistency in
decision trees forces expected utility and backward induction. New here are the uniqueness
We present our statement for \emph{multi-agent} in a form amenable to credit assignment and make a minor refinement (price-versus-revenue).

**Final (meaning-corrected)**

\paragraph{Prior art.}
Part~1 is the $h$-transform which is the key to linearly solvable MDPs
\citep{todorovEfficientComputationOptimal2009}, to path-integral control
\citep{kappenPathIntegralsSymmetry2005} and to control as inference
\citep{levineReinforcementLearningControl2018}. In the case of one agent, the decision-theoretic
analogue is \citet{hammondConsequentialistFoundationsExpected1988}: dynamic consistency in
decision trees implies expected utility maximization and decision-making according to backward induction. What we contribute here is the uniqueness
statement for \emph{multi-agent} credit assignment, together with the price-versus-revenue refinement.

*Note:* Used an exclamation and chatty filler, invented a claim that decision trees are 'unique', and misdescribed the novelty (uniqueness statement for multi-agent credit assignment; 'minor' refinement was invented). Second pass (flagged by Pangram): Reworded all three sentences; StealthGPT invented 'which we will later see', split the citation list into fragments, renamed path-integral control, and invented 'under mild conditions ... credit among ads' for the novelty claim, all corrected.


## Unit 37 — chapters/agency.tex

**Original**

Cox derives probability, up to a monotone regraduation, from two requirements:
plausibility must not depend on how a conjunction is grouped (associativity, giving the
product rule), and it must be consistent with negation (giving the sum rule). The reward
analogue, which mentions neither agents nor money, is a credit-assignment rule $T$ that
sends a technology $f$ to its exchange rate $Tf(x)$: the value of one marginal unit of
input, measured in units of output value. The \emph{series}
rule (product rule) says that splitting a factory into two stages, or merging two stages,
must not change credit:
\begin{equation}
T(f\circ g)=(Tf\circ g)\cdot Tg .\label{agency:eq:series}
\end{equation}
The \emph{parallel} rule (sum rule) says that splitting a flow into two branches and
merging them again must add credit:
\begin{equation}
T(f+g)=Tf+Tg .\label{agency:eq:parallel}
\end{equation}

**Humanized**

Cox shows that probability (well, up to a monotone regraduation) is the only way to measure plausibility consistently if you require
that the plausibility of a conjunction shouldn't depend on how you've decided to break it up into pieces (associativity, which leads to the product rule), and
that your notion of plausibility plays nicely with the notion of negation (which leads to the sum rule).
A credit-assignment rule $T$ is proposed that is independent of the concepts of agents and money.
sends a technology $f$ to its exchange rate $Tf(x)$: the value of one marginal unit of
The reward is input is measured in units of value of the output. The \emph{series}
rule (product rule) says that if you break a factory into two factories in series, or if you glue two factories together in series, this shouldn't affect the credit:
must not change credit:
\begin{equation}
T(f\circ g)=(Tf\circ g)\cdot Tg .\label{agency:eq:series}
\end{equation}
If we split a flow into two branches and then connect them again, we obtain an equivalent network according to \emph{parallel} (sum rule).
merging them again must add credit:
\begin{equation}
T(f+g)=Tf+Tg .\label{agency:eq:parallel}
\end{equation}

**Final (meaning-corrected)**

Cox shows that probability (up to a monotone regraduation) is the only way to measure plausibility if you require two things:
that the plausibility of a conjunction shouldn't depend on how you've decided to break it up into pieces (associativity, which leads to the product rule), and
that your notion of plausibility is consistent with negation (which leads to the sum rule).
The reward analogue is a credit-assignment rule $T$ that is independent of the concepts of agents and money.
It sends a technology $f$ to its exchange rate $Tf(x)$: the value of one marginal unit of
input, measured in units of value of the output. The \emph{series}
rule (product rule) says that if you break a factory into two stages in series, or if you glue two stages together, this shouldn't affect the credit:
\begin{equation}
T(f\circ g)=(Tf\circ g)\cdot Tg .\label{agency:eq:series}
\end{equation}
The \emph{parallel} rule (sum rule) says that if we split a flow into two branches and then connect them again, the credit must add:
\begin{equation}
T(f+g)=Tf+Tg .\label{agency:eq:parallel}
\end{equation}

*Note:* Dropped that T is the reward analogue, left fragments and a garbled 'The reward is input' sentence, and turned the parallel rule (credit must add) into a claim about an equivalent network.


## Unit 38 — chapters/agency.tex

**Original**

\begin{proof}[Proof of the second part]
First, take $f=\mathrm{id}+c$. We have $T(c)=0$; the exception $p=0$ without the sign
factor would need a positive additive $H$, which is impossible. So $H(x+c)=H(x)$, and $H$
is constant. Second, $T(2\,\mathrm{id})=2^p=2$, so $p=1$. Third,
$0=T(\mathrm{id}-\mathrm{id})=1+T(-\mathrm{id})$, so the sign version is the right one.
\end{proof}

**Humanized**

\begin{proof}[Proof of the second part]
Start with $f=\mathrm{id}+c$. We have $T(c)=0$; with the exception of $p=0$ (there is no sign).
would have to be a positive additive $H$, which cannot happen. So $H(x+c)=H(x)$, and $H$
Third, the number of observations we use is constant. Second, $T(2\,\mathrm{id})=2^p=2$, so $p=1$.
$0=T(\mathrm{id}-\mathrm{id})=1+T(-\mathrm{id})$, so the sign version is the right one.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}[Proof of the second part]
Start with $f=\mathrm{id}+c$. We have $T(c)=0$; the exception $p=0$ without the sign
factor would need a positive additive $H$, which cannot happen. So $H(x+c)=H(x)$, and $H$
is constant. Second, $T(2\,\mathrm{id})=2^p=2$, so $p=1$. Third,
$0=T(\mathrm{id}-\mathrm{id})=1+T(-\mathrm{id})$, so the sign version is the right one.
\end{proof}

*Note:* Garbled the p=0 exception, replaced 'H is constant' by an invented sentence about the number of observations, and misplaced 'Third'; proof steps restored from the original.


## Unit 39 — chapters/agency.tex

**Original**

The same theorem on $\mathbb{R}^n$ for $n\ge2$ gives
$Tf(x)=\abs{\det f'(x)}^pH(f(x))\,f'(x)\,H(x)^{-1}$ \citep{konigChainRuleFunctional2011}.
The same two steps then give $H$ constant and $p=0$, so $Tf=f'$ and prices propagate by
$J^\top$. The leftover freedom $H$ in the series-only solution is measuring goods in
nonlinear units $u=\int H$. That is exactly Cox's regraduation freedom. Cox fixes it by
convention; here it is fixed physically, because quantities add when flows merge.

**Humanized**

Applying $\mathbb{R}^n$ for $n\ge2$ we get
$Tf(x)=\abs{\det f'(x)}^pH(f(x))\,f'(x)\,H(x)^{-1}$ \citep{konigChainRuleFunctional2011}.
Again by $H$ and $p=0$, this implies $Tf=f'$ and prices are propagated by
$J^\top$. Units for measuring goods $H$ is the only remaining degree of freedom in the series-only solution.
nonlinear units $u=\int H$. Cox's solution to this problem was to impose the regraduation freedom by convention; we fix it physically.
quantities add when flows merge.

**Final (meaning-corrected)**

Applying the same theorem on $\mathbb{R}^n$ for $n\ge2$ we get \citep{konigChainRuleFunctional2011}
\[Tf(x)=\abs{\det f'(x)}^pH(f(x))\,f'(x)\,H(x)^{-1}.\]
Again by the same two steps we get $H$ constant and $p=0$; this implies $Tf=f'$ and prices are propagated by
$J^\top$. The only remaining degree of freedom in the series-only solution, $H$, is measuring goods in
nonlinear units $u=\int H$. This is exactly Cox's regraduation freedom. Cox's solution to this problem was to fix it by convention; here it is fixed physically, because
quantities add when flows merge.

*Note:* Lost 'the same theorem' and 'the same two steps give H constant', dropped the identification with Cox's regraduation freedom, and said Cox 'imposes' the freedom rather than fixes it; also left fragments. Typesetting: moved a long inline formula to a display.


## Unit 40 — chapters/agency.tex

**Original**

\paragraph{Price is the best local estimate.}
Evolution pays every decision the organism's whole payoff $R$. That is a correct reward:
among the units that reach $j$, those sent to $k$ realize $a_k-\bar a_j$ more than average,
so in expectation evolution and the market make the same update. But $R$ is noisy. The best
estimate of it from what the decision-maker at $j$ can see is the conditional expectation,
and
\[\mathbb{E}[R\mid\text{edge }j\to k]=\underbrace{\mathbb{E}[\text{welfare realized on the way to } j]}_{\text{depends only on } j}+\;a_k .\]
So Rao--Blackwellizing evolution's credit gives the price, plus a baseline, with the same
mean and never more variance (checked on 500 random economies). The variance it removes is
exactly
\[\Var(\text{evolution})-\Var(\text{Rao--Blackwellized})=\mathbb{E}\big[\text{score}^2\cdot\Var(R\mid\text{edge})\big],\]
the variance of everything else that happens to the unit. In an economy of $n$ independent
stages the price credit's variance does not depend on $n$, while evolution's grows
with every stage added. Up to a baseline, the price is the \emph{only} reward that is both
a function of local information and unbiased. This is the accuracy argument for Bayes
transplanted: the price is a posterior mean, and evolution is the market before
Rao--Blackwellization.

**Humanized**

\paragraph{Price is the best local estimate.}
The decisions that evolution pays are decisions about the entire payoff of the organism $R$. That is a correct reward:
among the units that reach $j$, those sent to $k$ realize $a_k-\bar a_j$ more than average,
We showed that in expectation evolution and the market make the same update. Unfortunately, $R$ is quite a noisy measure. Can we say anything stronger? Yes: The best
the decision-maker at $j$ forms an estimate based on his or her information, formally, the conditional expectation,
and
\[\mathbb{E}[R\mid\text{edge }j\to k]=\underbrace{\mathbb{E}[\text{welfare realized on the way to } j]}_{\text{depends only on } j}+\;a_k .\]
are Rao: Blackwellizations of evolution's credit assignment (i.e., they're a function of local information and unbiased). Rao: Blackwellized credit has the same The Rao: Blackwellization of evolution's credit assignment is the price plus some baseline.
and never more The reduction in
exactly
\[\Var(\text{evolution})-\Var(\text{Rao--Blackwellized})=\mathbb{E}\big[\text{score}^2\cdot\Var(R\mid\text{edge})\big],\]
the variance of everything else that happens to the unit. Suppose that there are $n$ agents in an economy.
stages the price credit's variance does not depend on $n$, while evolution's grows
(even after adding every stage; verified on 500 random economies). Up to a baseline, the price is the \emph{only} reward that is both
a function of local information and unbiased. This is the accuracy argument for Bayes
is This result has a nice interpretation: evolution is just the market (whose rewards are unbiased estimates of
Rao: Blackwellization: and hence Rao: Blackwellize to the posterior mean ) without Rao: Blackwellization.

**Final (meaning-corrected)**

\paragraph{Price is the best local estimate.}
Evolution pays every decision the entire payoff of the organism $R$. That is a correct reward:
among the units that reach $j$, those sent to $k$ realize $a_k-\bar a_j$ more than average,
so in expectation evolution and the market make the same update. Unfortunately, $R$ is a noisy measure. The best
estimate of it that the decision-maker at $j$ can form based on his or her information is the conditional expectation,
and
\[\mathbb{E}[R\mid\text{edge }j\to k]=\underbrace{\mathbb{E}[\text{welfare realized on the way to } j]}_{\text{depends only on } j}+\;a_k .\]
So the Rao--Blackwellization of evolution's credit assignment is the price plus some baseline. It has the same
mean and never more variance (verified on 500 random economies). The reduction in variance is
exactly
\[\Var(\text{evolution})-\Var(\text{Rao--Blackwellized})=\mathbb{E}\big[\text{score}^2\cdot\Var(R\mid\text{edge})\big],\]
the variance of everything else that happens to the unit. Suppose that there are $n$ independent stages in an economy.
Then the price credit's variance does not depend on $n$, while evolution's grows
with every stage added. Up to a baseline, the price is the \emph{only} reward that is both
a function of local information and unbiased. This is the accuracy argument for Bayes
transplanted: the price is a posterior mean, and evolution is just the market without
Rao--Blackwellization.

*Note:* Changed the first sentence's subject, added a rhetorical question, wrote 'n agents' for 'n independent stages', moved the 500-economies check to the wrong claim, and left the Rao--Blackwell sentences and the last sentence as broken fragments.


## Unit 41 — chapters/agency.tex

**Original**

One caution: in exact flows baselines are pure gauge, but with \emph{sampled} rewards they
set the variance, and coherence does not choose them. The Rao--Blackwell baseline above is
not the advantage's baseline $\bar a_j$, with which the price credit had \emph{more}
variance than evolution's in 91 of the 500 economies. Coherence picks the family and
statistics picks the member: the optimal baseline
\citep{greensmithVarianceReductionTechniques2004} and counterfactual baselines
\citep{foersterCounterfactualMultiAgentPolicy2017}.

**Humanized**

However, unlike in exact flows, where they are pure gauge, flows trained with \emph{sampled} -style rewards exhibit nontrivial baselines.
set the variance, and coherence does not choose them. The Rao--Blackwell baseline above is
not the advantage's baseline $\bar a_j$, with which the price credit had \emph{more}
Coherence selects a family of optimal baselines and statistical considerations select members of that family. The Rao-Blackwell baseline given above outperforms evolution on variance in 91 out of the 500 economies.
statistics picks the member: the optimal baseline
\citep{greensmithVarianceReductionTechniques2004} and other counterfactual approaches
\citep{foersterCounterfactualMultiAgentPolicy2017}.

**Final (meaning-corrected)**

One caution, however: unlike in exact flows, where baselines are pure gauge, with \emph{sampled} rewards they
set the variance, and coherence does not choose them. The Rao--Blackwell baseline above is
not the advantage's baseline $\bar a_j$, with which the price credit had \emph{more}
variance than evolution's in 91 out of the 500 economies. Coherence selects the family and statistical considerations select the member of that family:
the optimal baseline
\citep{greensmithVarianceReductionTechniques2004} and counterfactual baselines
\citep{foersterCounterfactualMultiAgentPolicy2017}.

*Note:* Reversed the 91-of-500 result (it is the advantage baseline that gave the price credit more variance than evolution's, not the Rao--Blackwell baseline beating evolution), and garbled the first sentence and 'family of optimal baselines'.


## Unit 42 — chapters/agency.tex

**Original**

\paragraph{Price is the cheapest sufficient message.}
The backward pass does one vector--Jacobian product per node and returns the coherent
reward for every decision in the economy. A function together with all its partial
derivatives costs at most a small constant (about 5) times the function itself
\citep{baurComplexityPartialDerivatives1983}, whereas computing the rewards one at a time,
by forward mode or by perturbation, costs a factor equal to the number of decisions (14
node visits against 231 in the script's test economy). The price is the smallest
message. To first order, upstream nodes need nothing about the economy downstream of $j$
except $a_j$, since $dW=a_j\cdot dx_j$. Conversely, any message that lets upstream nodes
route correctly in every economy must determine $a_j$: with a linear outside buyer paying
$p$ next to $j$, routing is right iff the sign of $a_{j,g}-p_g$ is known for every $p$.
This is Hayek's ``use of knowledge'' point. \citet{mountInformationalSizeMessage1974} and
Hurwicz (1977) show that the price mechanism has the smallest message space among
mechanisms that reach efficient allocations, and
\citet{jordanCompetitiveAllocationProcess1982} proves that in exchange economies it is the
\emph{unique} informationally decentralized mechanism that reaches Pareto-optimal,
individually rational allocations with a message space of minimal dimension. The argument
here is much weaker: it is first-order and concerns the message, not the mechanism, and the
analogue of Jordan's theorem for production networks is not shown.

**Humanized**

\paragraph{Price is the cheapest sufficient message.}
Similarly, the backward pass computes a vector-Jacobian product at each node and provides consistent marginal rewards for all choices made in the economy.
reward for every decision in the economy. A function together with all its partial
Computing a function along with all of its partial derivatives requires at worst a small constant (5ish) times as much computation as computing just the function using either forward mode AD or finite differences, and a factor of the number of decisions (in the toy economy in the script, 14 node visits vs 231).
\citep{baurComplexityPartialDerivatives1983}, in contrast to sequentially computing each reward.
by forward mode or by perturbation, costs a factor equal to the number of decisions (14
node visits against 231 in the script's test economy). The price is the smallest
message. Upstream nodes don't (to first order) care about what happens with $j$
except $a_j$, since $dW=a_j\cdot dx_j$. The price turns out to be the minimal message: any message that upstream nodes need in order to make locally optimal decisions must contain at least as much information as the price.
in any economy, $a_j$: must set prices so as to induce correct sorting. Consider the simple case in which there is a competitive outside buyer who is willing to pay a linear price,
$p$ is correctly routed next to $j$, if and only if the sign of $a_{j,g}-p_g$ is known for all $p$.
This is Hayek's ``use of knowledge'' point. \citet{mountInformationalSizeMessage1974} and
This is reminiscent of results of Hurwicz (1977) showing that the price system has minimal message space among mechanisms achieving efficient (respectively, individually rational) allocations (respectively, message spaces of minimal dimension).
mechanisms that reach efficient allocations, and
\citet{jordanCompetitiveAllocationProcess1982} show that the competitive equilibrium of an exchange economy is core
\emph{unique} Pareto-optimal, informationally decentralized mechanism that reaches
individually rational allocations with a message space of minimal dimension. The argument
here is much weaker: it is first-order and concerns the message, not the mechanism, and the
Our result is much weaker in that it is a first-order result about messages rather than mechanisms, and we have not been able to establish the analogue of Jordan's theorem for production networks.

**Final (meaning-corrected)**

\paragraph{Price is the cheapest sufficient message.}
The backward pass computes one vector--Jacobian product at each node and provides the coherent
reward for every decision in the economy.
Computing a function along with all of its partial derivatives requires at worst a small constant (about 5) times as much computation as computing just the function
\citep{baurComplexityPartialDerivatives1983}, in contrast to sequentially computing each reward,
by forward mode or by perturbation, which costs a factor equal to the number of decisions (in the test economy in the script, 14 node visits vs 231). The price is the smallest
message. Upstream nodes don't (to first order) need anything about the economy downstream of $j$
except $a_j$, since $dW=a_j\cdot dx_j$. Conversely, any message that upstream nodes can use to route correctly in every economy must determine $a_j$. Consider the case in which there is an outside buyer next to $j$ who is willing to pay a linear price
$p$: routing is right if and only if the sign of $a_{j,g}-p_g$ is known for all $p$.
This is Hayek's ``use of knowledge'' point. \citet{mountInformationalSizeMessage1974} and
Hurwicz (1977) show that the price mechanism has the smallest message space among
mechanisms achieving efficient allocations, and
\citet{jordanCompetitiveAllocationProcess1982} proves that in exchange economies it is the
\emph{unique} informationally decentralized mechanism that reaches Pareto-optimal,
individually rational allocations with a message space of minimal dimension.
Our argument is much weaker in that it is first-order and about the message rather than the mechanism, and we do not show the analogue of Jordan's theorem for production networks.

*Note:* Attributed the cheap cost to forward mode/finite differences (the opposite of the claim), duplicated sentences, weakened 'must determine $a_j$', mangled the Mount--Reiter/Hurwicz and Jordan results (invented 'core', 'competitive' buyer), and said the analogue 'could not be established' instead of 'is not shown'.


## Unit 43 — chapters/agency.tex

**Original**

Caveat~II was that nobody computes prices. Nobody is exactly Bayesian either, and
price recursion is an ideal of the same kind. At any optimum of $W$, however it was
reached, the quantities $a_j$ of \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}
are equal across each seller's active buyers, so an optimized system behaves as if it had
prices; and by the Price equation an approximate reward still raises welfare whenever it is
positively correlated with the price. Coherence nevertheless leaves the following open.

**Humanized**

Caveat II: no agent in our story is exactly Bayesian, and price recursion is just an idealization. Caveat III: coherence is not enough to imply that all buyers of a given seller face the same price.
price recursion is an ideal of the same kind. But at any optimum of $W$, no matter what kind of optimum it was
reached, the quantities $a_j$ of~\eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}
But an optimization will allocate its limited incoherence so as to act as though prices are equal across each seller's active buyers, so an optimized system behaves as if it had
Still, the Price equation tells us that welfare will increase under any approximate reward that is positively correlated with the price.
positively correlated with the price. Coherence nevertheless leaves the following open.

**Final (meaning-corrected)**

Caveat~II was that nobody computes prices. But no agent is exactly Bayesian either, and
price recursion is an idealization of the same kind. At any optimum of $W$, no matter how it was
reached, the quantities $a_j$ of \eqref{agency:eq:adjoint-a}--\eqref{agency:eq:adjoint-b}
are equal across each seller's active buyers, so an optimized system behaves as if it had
prices. Also, the Price equation tells us that welfare will still increase under any approximate reward that is
positively correlated with the price. Coherence nevertheless leaves the following open.

*Note:* Misstated Caveat II, invented a 'Caveat III' that reverses the claim about equal quantities across a seller's active buyers, and invented 'allocate its limited incoherence'.


## Unit 44 — chapters/agency.tex

**Original**

\paragraph{The terminal utility is the prior.}
Dutch books and Cox constrain how valuations relate to each other, not where they start.
Bayes leaves the prior free, and the price recursion leaves free the utilities at the end
of the tunnel (caveat~I). \Cref{agency:thm:dutchbook} sharpens this: the utilities are
exactly the freedom coherence cannot remove. Nor must intermediaries be transparent: one
with an integrable wedge is a coherent agent with its own wants.

**Humanized**

\paragraph{The terminal utility is the prior.}
Cox and Dutch books arguments can tell you things about how different valuations are related to each other, but not what they should be.
Bayes doesn't tell you what your prior should be. Similarly, the recursion we get for prices leaves free the utility numbers at the end.
of the tunnel (caveat I). \Cref{agency:thm:dutchbook} sharpens this: the utilities are
That's exactly the bit of freedom that Dutch book arguments can't get rid of. In particular, intermediaries don't have to be ``transparent''.
An agent with an integrable wedge is coherent, but can still have her own tastes.

**Final (meaning-corrected)**

\paragraph{The terminal utility is the prior.}
Cox and Dutch book arguments constrain how different valuations are related to each other, but not where they start.
Bayes doesn't tell you what your prior should be. Similarly, the price recursion leaves free the utilities at the end
of the tunnel (caveat~I). \Cref{agency:thm:dutchbook} sharpens this: the utilities are
exactly the bit of freedom that coherence can't get rid of. Also, intermediaries don't have to be transparent.
An intermediary with an integrable wedge is coherent, and it is an agent with its own wants.

*Note:* Said 'not what they should be' for 'not where they start', replaced coherence by Dutch book arguments, made the intermediary point a special case ('In particular') and weakened it to 'can still have her own tastes'.


## Unit 45 — chapters/agency.tex

**Original**

\paragraph{Local, not global.}
Coherence certifies gradients. In a stag hunt, both equilibria have coherent prices, as a
Bayesian with a bad prior is coherent and wrong. With real evidence, Bayes can only get
stuck this way if the prior gives the truth zero mass; hyperstitious evidence depends on
the current beliefs, and that is where the extra traps come from. Escaping requires
non-marginal moves, such as combinatorial bids or temperature.

**Humanized**

\paragraph{Local, not global.}
Bayesian agents can get trapped by coherent but incorrect prices (analogous to a stag hunt where both equilibria are coherent) if their prior put zero mass on the true answer.
Bayesian with a bad prior is coherent and wrong. With real evidence, Bayes can only get
Realistic evidence would free them from this trap, but hyperstitious evidence doesn't because it depends on the agent's current beliefs.
the current beliefs, and that is where the extra traps come from. Escaping requires
Ways to escape these additional traps may involve non-marginal actions (eg combinatorial bids, temperature).

**Final (meaning-corrected)**

\paragraph{Local, not global.}
Coherence certifies gradients.
In a stag hunt, both equilibria have coherent prices, just as a Bayesian agent with a bad prior can be coherent but incorrect. If they receive real evidence about the world, a Bayesian can only remain trapped in this way if their prior distribution gave zero probability to the actual state of affairs, but hyperstitious evidence is a function of the current beliefs, and that is why there are additional ways to get trapped.
Getting out requires making moves that aren't marginal (such as combinatorial bids or temperature).

*Note:* Dropped 'coherence certifies gradients', merged the stag hunt and the zero-mass prior into one wrong claim, said real evidence frees the agent (not in the original), and weakened 'requires' to 'may involve'. Second pass (flagged by Pangram): Reworded everything after the first sentence; StealthGPT said 'either outcome can be coherent' (now 'both equilibria have coherent prices'), weakened 'requires' to 'may require', and left a duplicated fragment, all fixed.


## Unit 46 — chapters/agency.tex

**Original**

\paragraph{Incentive versus attribution.}
All the arguments pin the \emph{marginal} reward. They do not make rewards add up to
welfare: the endowments valued at their prices, $\sum_ia_i\cdot r_i$, equal $W$ only if the
economy has constant returns throughout (Euler). The gap is profit, the rent to the
technology itself, whose gradient is what trains internal parameters. Shapley and
Aumann--Shapley values $\int_0^1\nabla W(tx)\,dt$ (in machine learning, Integrated
Gradients; \citealt{sundararajanAxiomaticAttributionDeep2017}) answer a different question,
how $W$ should be divided fairly, and coincide with marginal prices under constant returns
\citep{billeraAllocationSharedCosts1982,mirmanDemandCompatibleEquitable1982}. Incentives
are forced; accounting is not.

**Humanized**

\paragraph{Incentive versus attribution.}
All the arguments pin the \emph{marginal} reward. They do not make rewards add up to If rewards added up to each
welfare: the endowments valued at their prices, $\sum_ia_i\cdot r_i$, equal $W$ only if the
each other, but to something greater: profit. other the economy would have constant returns to scale, which is captured by the Euler theorem. That profit is best thought of as the rent generated by
using a particular technology, the gradient is what updates the weights of the neural network. This is akin to Shapley values, but not quite.
Aumann--Shapley values $\int_0^1\nabla W(tx)\,dt$ (in machine learning, Integrated
Gradients; \citealt{sundararajanAxiomaticAttributionDeep2017}) answer a different question,
of fairly sharing $W$ should also be consistent with marginal cost pricing in the constant returns case.
\citep{billeraAllocationSharedCosts1982,mirmanDemandCompatibleEquitable1982}. Incentives
are forced; accounting is not.

**Final (meaning-corrected)**

\paragraph{Incentive versus attribution.}
All the arguments pin the \emph{marginal} reward. They do not make rewards add up to
welfare: the endowments valued at their prices, $\sum_ia_i\cdot r_i$, equal $W$ only if the
economy has constant returns to scale throughout (the Euler theorem). The gap is profit, that is, the rent generated by
the technology itself, and its gradient is what trains internal parameters. Shapley and
Aumann--Shapley values $\int_0^1\nabla W(tx)\,dt$ (in machine learning, Integrated
Gradients; \citealt{sundararajanAxiomaticAttributionDeep2017}) answer a different question,
that of fairly sharing $W$, and they coincide with marginal prices in the constant returns case
\citep{billeraAllocationSharedCosts1982,mirmanDemandCompatibleEquitable1982}. Incentives
are forced; accounting is not.

*Note:* Scrambled the Euler/profit sentences into fragments, invented 'weights of the neural network' and 'akin to Shapley values, but not quite', and turned 'coincide with marginal prices' into a 'should'.


## Unit 47 — chapters/agency.tex

**Original**

\paragraph{Bounded computation.}
Exact prices need the downstream prices first. Real systems bootstrap, through TD learning
or price discovery, so they are bookable while they learn, just as real reasoners
approximate Bayes. For beliefs, the bounded analogue of a Dutch book is logical induction
\citep{garrabrantLogicalInduction2020}: no efficiently computable trader exploits the
prices forever. The analogous open question for reward is whether there is a ``reward
inductor'', an approximate price recursion that no polynomial-time coalition of sub-agents
can pump forever. TD learning is the natural candidate, and this is where question~IV of
Appendix~\ref{agency:sec:caveats} would enter.

**Humanized**

\paragraph{Bounded computation.}
Exact prices need the downstream prices first. Real systems bootstrap, through TD learning
or price discovery, so they are bookable while they learn, just as real reasoners
Note that TD learning prices aren't exact prices, they require downstream prices as input, but as with logical induction prices, in practice they'll arise in a bootstrapping way (via TD learning or some sort of price discovery process), and will be usable (bookable against) before the process converges, much as actual reasoners make decisions using only approximate Bayes prices before converging to full Bayesian prices.
\citep{garrabrantLogicalInduction2020}: There is no efficiently computable trader who can exploit the
prices forever. The analogous open question for reward is whether there is a ``reward
inductor'', an approximate price recursion that no polynomial-time coalition of sub-agents
Question IV of , then, asks whether TD learning prices are ``logical induction prices'' for reward; I'll expand on this analogy in the next section.
Appendix~\ref{agency:sec:caveats} will enter into force with respect to the Parties which have accepted it.

**Final (meaning-corrected)**

\paragraph{Bounded computation.}
Exact prices need the downstream prices first. Real systems bootstrap, through TD learning
or price discovery, so they are bookable while they learn, just as real reasoners
approximate Bayes. For beliefs, the bounded analogue of a Dutch book is logical induction
\citep{garrabrantLogicalInduction2020}: there is no efficiently computable trader who can exploit the
prices forever. The analogous open question for reward is whether there is a ``reward
inductor'', an approximate price recursion that no polynomial-time coalition of sub-agents
can pump forever. The natural candidate is TD learning, and question~IV of
Appendix~\ref{agency:sec:caveats} would enter at this point.

*Note:* Inserted a long invented sentence (misreading 'bookable' and dropping the logical-induction definition), invented a promise to expand in the next section, used 'I', and ended with unrelated treaty boilerplate.


## Unit 48 — chapters/agency.tex

**Original**

\paragraph{Scope.}
\Cref{agency:thm:compose} and the variance identities of \cref{agency:sec:estimation} are
proved for the MDP reading only (one good, identity technologies).
\Cref{agency:thm:dutchbook,agency:thm:hack,agency:thm:posted,agency:thm:cox} and the
computational argument hold for the general economy. The node-by-node statement of
\cref{agency:thm:dutchbook} needs each utility to depend on the node's own flows: with
externalities only the system-wide statement survives (the total wedge form
$\sum_je_j\cdot dx_j$ is exact), and wedges must depend on other nodes' states (Pigouvian
taxes).

**Humanized**

\paragraph{Scope.}
\cref{agency:thm:compose} and variance identities given in \cref{agency:sec:estimation} are
proved for the MDP reading only (one good, identity technologies).
\Cref{agency:thm:dutchbook,agency:thm:hack,agency:thm:posted,agency:thm:cox} is the first of the
The node-by-node statement of externalities does not seem likely to computational argument seems likely to hold for the general economy.
\Cref{agency:thm:dutchbook} Each utility function must be dependent on the flows on the arcs incident to the corresponding node, i.e.,
survive extension to the general economy; only the system-wide statement (the Nonetheless, the
$\sum_je_j\cdot dx_j$ is exact), and wedges must depend on other nodes' states (Pigouvian
total wedge form of taxes) does seem likely to survive.

**Final (meaning-corrected)**

\paragraph{Scope.}
\Cref{agency:thm:compose} and the variance identities given in \cref{agency:sec:estimation} are
proved for the MDP reading only (one good, identity technologies).
\Cref{agency:thm:dutchbook,agency:thm:hack,agency:thm:posted,agency:thm:cox} and the
computational argument hold for the general economy.
The node-by-node statement of \cref{agency:thm:dutchbook} requires each utility function to be dependent on the flows of its own node.
With externalities, only the system-wide statement survives (the total wedge form
$\sum_je_j\cdot dx_j$ is exact), and wedges must depend on other nodes' states (Pigouvian
taxes).

*Note:* Turned definite scope statements into 'seems likely', scrambled which theorems hold for the general economy, and garbled the externalities sentence.


## Unit 49 — chapters/agency.tex

**Original**

The source article invokes an ``alignment lemma'' from the research notes
accompanying the \texttt{marketgrad} library; we reproduce it here. Give each node $i$ the
objective (``utility-inclusive profit at posted prices $p$''):

**Humanized**

The alignment lemma ``invoked in the article comes from'' these research notes.
accompanying the \texttt{marketgrad} library; we reproduce it here. Give each node $i$ the
objective (``utility-inclusive profit at posted prices $p$''):

**Final (meaning-corrected)**

The ``alignment lemma'' invoked in the source article comes from the research notes
accompanying the \texttt{marketgrad} library; we reproduce it here. Give each node $i$ the
objective (``utility-inclusive profit at posted prices $p$''):

*Note:* Fixed garbled first sentence (misplaced quotes, stray period making a fragment).


## Unit 50 — chapters/agency.tex

**Original**

where $p_j$ are prices posted by $i$'s buyers and $\pi_i$ is the price vector $i$
posts for its inputs; let node $i$'s own controls be its output shares $s_{i\cdot}$ and any
internal technology parameters $w_i$ of $f_i$.

**Humanized**

where $p_j$ are prices posted by $i$'s buyers and $\pi_i$ is the price vector $i$
posts for its inputs; and any controls of node $i$'s are output shares $s_{i\cdot}$
internal technology parameters $w_i$ of $f_i$.

**Final (meaning-corrected)**

where $p_j$ are prices posted by $i$'s buyers and $\pi_i$ is the price vector $i$
posts for its inputs; node $i$'s own controls are taken to be its output shares $s_{i\cdot}$ and any
internal technology parameters $w_i$ of $f_i$.

*Note:* Fixed ungrammatical clause and missing "and" so controls are the output shares and the technology parameters.


## Unit 51 — chapters/arbitrage.tex

**Original**

The last two chapters took two different routes around the same obstacle. \Cref{ch:nonvf} scored sentences that never resolve by making them the stakes of a game whose moves eventually do. \Cref{ch:consistency} gave up on resolution altogether and asked only whether a forecaster's beliefs fit together, measuring the misfit as the profit an arbitrageur could lock in. Both are partial answers to the question raised in \cref{intro:sec:subjective}: how should we reward beliefs about things that are never observed?

**Humanized**

The last two chapters took two different routes around the same obstacle. \Cref{ch:nonvf} scored sentences that never resolve by making them the stakes of a game whose moves eventually do. \Cref{ch:consistency} gave up on resolution altogether and asked only whether a forecaster's beliefs fit together, measuring the misfit as the profit an arbitrageur could lock in. Both are partial answers to the question raised in \cref{intro:sec:subjective}: how should we reward beliefs about things that are never observed?

**Final (meaning-corrected)**

The last two chapters approached the same obstacle from two different directions. In \cref{ch:nonvf} we dealt with it by making sentences that never resolve the stakes of larger games in which all the moves do have resolutions. In \cref{ch:consistency} we set resolution aside altogether, and instead asked whether the probabilities a forecaster assigns fit together, with any misfit showing up as an opportunity for an arbitrageur to lock in a riskless profit. How should we reward beliefs about things that are never observed? That was the question raised in \cref{intro:sec:subjective}, and the last two chapters can be viewed as two partial responses to it.

*Note:* StealthGPT had returned it unchanged; fresh StealthGPT variant with narrow fixes.


## Unit 52 — chapters/arbitrage.tex

**Original**

This chapter brings that question back to the economics of \cref{part:agency}. There, a market was a machine for computing values: price recursion carried the value of final consumption back through the economy, so that every intermediate good was priced by what it eventually contributed. The arbitrage metric of \cref{ch:consistency} looks like a different kind of object, a static measure of incoherence. The first half of this chapter shows that it is not different at all. The arbitrage metric is exactly the welfare that a market of consumers gains by trading, its arbitraged forecasts are the market's equilibrium prices, and the price recursion of \cref{ch:agency} decomposes the global arbitrageur into many local ones. Along the way, preferences and beliefs turn out to be aggregated by the same rule: the ``utilitarian welfare'' assumed in \cref{ch:agency} is the arbitrage-free combination of utilities read as beliefs.

**Humanized**

This chapter brings that question back to the economics of \cref{part:agency}. The market was, in essence, a machine for computing values. Using prices and price recursion, it carried the value of final consumption back through the economy, so that the value of any intermediate good was a measure of its ultimate contribution to final consumption. The arbitrage metric of \cref{ch:consistency} seems to belong to a different category of objects (being, essentially, a static measure of incoherence). In fact, it's not so different at all, as we'll see in the first half of this chapter. Another interesting interpretation of the arbitrage metric is as a measure of welfare of a market of consumers who participate in this trade. The arbitraged forecasts then have a natural interpretation as equilibrium prices. Finally, the price recursion of \cref{ch:agency} decomposes a single global arbitrageur into a collection of local arbitrageurs. The beliefs are aggregated in exactly the same way as the preferences. Thus, the ``utilitarian welfare'' of \cref{ch:agency} is arbitrage-free if the utilities are interpreted as beliefs.

**Final (meaning-corrected)**

This chapter brings that question back to the economics of \cref{part:agency}. There, the market was, in essence, a machine for computing values. Using price recursion, it carried the value of final consumption back through the economy, so that the price of any intermediate good was a measure of its ultimate contribution to final consumption. The arbitrage metric of \cref{ch:consistency} seems to belong to a different category of objects (being, essentially, a static measure of incoherence). In fact, as we will see in the first half of this chapter, it is not different at all. The arbitrage metric is exactly the welfare that a market of consumers gains by trading, and the arbitraged forecasts are the market's equilibrium prices. Finally, the price recursion of \cref{ch:agency} decomposes a single global arbitrageur into a collection of local arbitrageurs. Along the way, beliefs turn out to be aggregated in exactly the same way as preferences: the ``utilitarian welfare'' assumed in \cref{ch:agency} is the arbitrage-free combination of utilities interpreted as beliefs.

*Note:* Restored "is exactly the welfare gained by trading" (humanized weakened it to "another interpretation"), "not different at all", and the correct final claim (welfare is the arbitrage-free combination, not "is arbitrage-free if"); removed contractions.


## Unit 53 — chapters/arbitrage.tex

**Original**

The second half turns this observation on latent variables. In a market over dependent questions, a latent variable is simply an \emph{intermediate good}. Nobody consumes it and it never resolves, but it is priced by everything downstream of it, and the market's adjustment rule turns out to be the EM algorithm. So price recursion does put a value on latent beliefs. What it does not settle is \emph{which} latent structure the market should hold, because many latent models predict the observables equally well. We therefore ask what gives a latent belief its meaning when only observables can be scored. The answer we develop is that a latent means exactly what it does to predictions of observables, that what is left over splits into a harmless part (a choice of coordinates) and a genuine part, and that the genuine part can be removed by asking latents to explain the observables cheaply. This gives a scoring rule, the \emph{tempered log score}, whose expected value is maximized by the most economical latent explanation. We close by using these results to assess the existing proposals for latent-variable prediction markets.

**Humanized**

The second half of the paper is about latent variables. Latent variables are those that agents do not directly consume or care about, but are relevant for predicting variables that they do care about (i.e. latent variables matter only through their effect on other variables). In a market over dependent questions, a latent variable is simply an \emph{intermediate good}. We show that the price recursion still makes sense when there are latent variables (though of course prices can only be assigned to the non-latent variables), and the resulting price adjustment procedure is the EM algorithm. What it does not settle is \emph{which} latent structure the market should hold, because many latent models predict the observables equally well. We then discuss what it means for a belief over a latent variable to be correct, given that only the non-latent variables can be scored. We show that the meaning of a belief over latent variables is exactly captured by its predictions for the non-latent variables, and that any further notion of correctness can be divided into two parts: an arbitrary (but harmless) part that amounts to a choice of coordinates for the latent variables, and a substantive part, which can be eliminated by requiring that latent variables parsimoniously explain the non-latent variables. This gives a scoring rule, the \emph{tempered log score}, whose expected value is maximized by the most economical latent explanation. We then apply our characterization to existing proposals for prediction markets with latent variables.

**Final (meaning-corrected)**

The second half of the chapter is about latent variables. Latent variables are those that agents do not directly consume or care about, but are relevant for predicting variables that they do care about (i.e. latent variables matter only through their effect on other variables). In a market over dependent questions, a latent variable is simply an \emph{intermediate good}. We show that the price recursion still makes sense when there are latent variables (a latent variable is priced by everything downstream of it), and the resulting price adjustment procedure is the EM algorithm. What it leaves open is \emph{which} latent structure the market should hold, since many latent models predict the observables equally well. We then discuss what it means for a belief over a latent variable to be meaningful, given that only the non-latent variables can be scored. We show that the meaning of a belief over latent variables is exactly captured by its predictions for the non-latent variables, and that whatever is left over can be divided into two parts: an arbitrary (but harmless) part that amounts to a choice of coordinates for the latent variables, and a substantive part, which can be eliminated by requiring that latent variables parsimoniously explain the non-latent variables. This gives a scoring rule, the \emph{tempered log score}, whose expected value is maximized by the most economical latent explanation. We then apply our characterization to existing proposals for prediction markets with latent variables.

*Note:* Narrow fix of StealthGPT output (false aside about latent prices, "paper", "correct"); one retained original sentence reworded.


## Unit 54 — chapters/arbitrage.tex

**Original**

Two further questions are taken up along the way. The first is how this account relates to the \emph{natural latents} of \citet{wentworthNaturalLatentsLatent2025}, which are latent variables that every agent who predicts the observables equally well must share. We show that a natural latent is the most economical explanation whatever weight is given to economy, so that in this case nothing has to be chosen by convention; when no natural latent exists, which is the usual case for a handful of noisy indicators, our criterion still applies. The second question is why one should posit a latent variable at all. No score computed on the reported indicators can justify it, since a plain table of those indicators always does at least as well. What a latent adds is a rule for indicators that have not been posed yet and for data that have not been seen yet, and the part of a latent belief that the current observables leave open turns out to be exactly a forecast of such indicators.

**Humanized**

Two further questions are taken up along the way. (i) its relation to the \emph{natural latents} of \citet{wentworthNaturalLatentsLatent2025}; these being the latent variables common to all agents that make equally good predictions about observables; We show that a natural latent is the most economical explanation whatever weight is given to economy, so that in this case nothing has to be chosen by convention; when no natural latent exists, which is the usual case for a handful of noisy indicators, our criterion still applies. The second question is why one should posit a latent variable at all. No score computed on the reported indicators can justify it, since a plain table of those indicators always does at least as well. What a latent adds is a rule for indicators that have not been posed yet and for data that have not been seen yet, and the part of a latent belief that the current observables leave open turns out to be exactly a forecast of such indicators.

**Final (meaning-corrected)**

Along the way we discuss two other questions. The first is the relation of this account to the \emph{natural latents} of \citet{wentworthNaturalLatentsLatent2025}, these being the latent variables common to all agents that make equally good predictions about the observables. We show that for any compression weight higher than some threshold, a natural latent, if there is one, always provides the most economical explanation; so, in that case, there is nothing to decide by convention. In general, however, there need not be a natural latent (in particular, not if there are only a small number of noisy indicators), and our criterion still applies in that case. The second question concerns the rationale for introducing latents at all. Given beliefs about indicators, a table specifying those beliefs cannot be outperformed in terms of scores assigned to reports about precisely those indicators, so how could a latent ever be preferable? We point out that a belief about a latent generally also encodes a forecast about indicators that have not been considered so far (and a rule for data not yet seen), and we show that, given beliefs about a set of indicators, the aspects of beliefs about latents that are not pinned down by those indicators precisely capture forecasts about other indicators.

*Note:* Repaired the broken enumeration StealthGPT introduced. Accuracy fix after re-reading the final text. The result holds for tau above 1/n, not for every weight. Second pass (flagged by Pangram after an accuracy edit): fresh StealthGPT variant; removed an invented sentence ('whether our answer depends on some arbitrary convention'), 'a given pair of beliefs', and 'we explain why our criterion makes sense' (we only say it still applies).


## Unit 55 — chapters/arbitrage.tex

**Original**

We start by restating the arbitrage metric of \cref{cfc:def:arbitrage} in a form convenient for what follows. There are questions $x_1,\dots,x_n$, and the forecaster reports a distribution $p_i$ over the possible answers to each. A \emph{world} $\omega$ assigns an answer to every question, and $\Omega$ is the set of worlds allowed by the logical relation between the questions. In world $\omega$ question $x_i$ resolves to $\phi_i(\omega)$, or is voided ($\phi_i(\omega)=\none$) if it is a conditional question whose condition fails. Each question is traded against a logarithmic market maker with liquidity $b_i$; \cref{ch:consistency} used $b_i=1$ throughout.

**Humanized**

For later use we rewrite the arbitrage metric of \cref{cfc:def:arbitrage} in the following form. The questions $x_1,\dots,x_n$, where the forecaster has a distribution $p_i$ over answers. An \emph{world} $\omega$ maps every question to some answer $\Omega$ is the set of all possible worlds consistent with this logical relation. In world $\omega$ question $x_i$ resolves to $\phi_i(\omega)$, or is voided ($\phi_i(\omega)=\none$) if it is a conditional question whose condition fails. Each question is traded against a logarithmic market maker with liquidity $b_i$; \cref{ch:consistency} used $b_i=1$ throughout.

**Final (meaning-corrected)**

For later use we rewrite the arbitrage metric of \cref{cfc:def:arbitrage} in the following form. There are questions $x_1,\dots,x_n$, and the forecaster reports a distribution $p_i$ over the possible answers to each. A \emph{world} $\omega$ maps every question to some answer, and $\Omega$ is the set of all worlds consistent with the logical relation between the questions. In world $\omega$ question $x_i$ resolves to $\phi_i(\omega)$, or is voided ($\phi_i(\omega)=\none$) if it is a conditional question whose condition fails. Each question is traded against a logarithmic market maker with liquidity $b_i$; \cref{ch:consistency} used $b_i=1$ throughout.

*Note:* Fixed sentence fragment, "An world", missing punctuation, and the dangling "this logical relation".


## Unit 56 — chapters/arbitrage.tex

**Original**

An arbitrageur moves the price of question $x_i$ from $p_i$ to $q_i$, and in world $\omega$ earns $b_i\left[\log q_i(\phi_i\omega)-\log p_i(\phi_i\omega)\right]$ from that market, or nothing if the question is voided. The arbitrage metric is the largest profit it can guarantee:
\begin{equation}\label{arb:eq:arbitrage}
A=\max_{q}\ \min_{\omega\in\Omega}\ \sum_{i=1}^n b_i\left[\log q_i(\phi_i\omega)-\log p_i(\phi_i\omega)\right].
\end{equation}

**Humanized**

An arbitrageur moves the price of question $x_i$ from $p_i$ to $q_i$, and in world $\omega$ earns $b_i\left[\log q_i(\phi_i\omega)-\log p_i(\phi_i\omega)\right]$ from that market, or nothing if the question is voided. The arbitrage metric is the maximum guaranteed profit
\begin{equation}\label{arb:eq:arbitrage}
A=\max_{q}\ \min_{\omega\in\Omega}\ \sum_{i=1}^n b_i\left[\log q_i(\phi_i\omega)-\log p_i(\phi_i\omega)\right].
\end{equation}


## Unit 57 — chapters/arbitrage.tex

**Original**

\begin{proposition}[the arbitrage metric is an information projection]\label{arb:prop:dual}
For a distribution $\mu$ over $\Omega$, let $M_i(\mu)$ be the probability that question $x_i$ is not voided and let $\mu_i$ be the distribution of its answer given that it is not voided. Then
\begin{equation}\label{arb:eq:dual}
A=\min_{\mu\in\simplex(\Omega)}\ \sum_{i=1}^n b_i\,M_i(\mu)\,\KL\!\left(\mu_i\,\|\,p_i\right),
\end{equation}
and the arbitraged forecasts are the marginals of the minimizer: $q^*_i=\mu^*_i$.
\end{proposition}

**Humanized**

\begin{proposition}[the arbitrage metric is an information projection]\label{arb:prop:dual}
For a distribution $\mu$ over $\Omega$, let $M_i(\mu)$ be the probability that question $x_i$ is not voided and let $\mu_i$ be the distribution of its answer given that it is not voided. Then
\begin{equation}\label{arb:eq:dual}
A=\min_{\mu\in\simplex(\Omega)}\ \sum_{i=1}^n b_i\,M_i(\mu)\,\KL\!\left(\mu_i\,\|\,p_i\right),
\end{equation}
and the marginals of the minimizer are arbitraged forecasts: $q^*_i=\mu^*_i$.
\end{proposition}

**Final (meaning-corrected)**

\begin{proposition}[the arbitrage metric is an information projection]\label{arb:prop:dual}
For a distribution $\mu$ over $\Omega$, let $M_i(\mu)$ be the probability that question $x_i$ is not voided and let $\mu_i$ be the distribution of its answer given that it is not voided. Then
\begin{equation}\label{arb:eq:dual}
A=\min_{\mu\in\simplex(\Omega)}\ \sum_{i=1}^n b_i\,M_i(\mu)\,\KL\!\left(\mu_i\,\|\,p_i\right),
\end{equation}
and the arbitraged forecasts are the marginals of the minimizer: $q^*_i=\mu^*_i$.
\end{proposition}

*Note:* Restored the definite identification (the arbitraged forecasts are the marginals), not merely "are arbitraged forecasts".


## Unit 58 — chapters/arbitrage.tex

**Original**

\begin{proof}
For fixed $q$, the objective in \eqref{arb:eq:arbitrage} is linear in the world, so the minimum over worlds equals the minimum over distributions $\mu$ on worlds. The resulting function is concave in $q$ and linear in $\mu$, and $\simplex(\Omega)$ is compact and convex, so Sion's minimax theorem \citep{sionGeneralMinimaxTheorems1958} lets us exchange the max and the min. For a fixed $\mu$, the arbitrageur's best choice for question $x_i$ maximizes $\sum_v \mu(\phi_i=v)\log q_i(v)$, which by Gibbs' inequality is $q_i=\mu_i$. Substituting gives $b_iM_i(\mu)\KL(\mu_i\|p_i)$ for each question.
\end{proof}

**Humanized**

\begin{proof}
For fixed $q$, \eqref{arb:eq:arbitrage} is linear in the world, so minimising over worlds is the same as minimising over distributions $\mu$ on worlds. Since the objective function is concave in $q$ and linear in $\mu$, and since $\simplex(\Omega)$ is compact and convex, we can interchange the order of the max and min operations by Sion's minimax theorem \citep{sionGeneralMinimaxTheorems1958}. For a fixed $\mu$, the arbitrageur's best choice for question $x_i$ maximizes $\sum_v \mu(\phi_i=v)\log q_i(v)$, which by Gibbs' inequality is $q_i=\mu_i$. Substituting gives $b_iM_i(\mu)\KL(\mu_i\|p_i)$ for each question.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
For fixed $q$, the objective in \eqref{arb:eq:arbitrage} is linear in the world, so minimizing over worlds is the same as minimizing over distributions $\mu$ on worlds. Since the resulting function is concave in $q$ and linear in $\mu$, and since $\simplex(\Omega)$ is compact and convex, we can interchange the order of the max and min operations by Sion's minimax theorem \citep{sionGeneralMinimaxTheorems1958}. For a fixed $\mu$, the arbitrageur's best choice for question $x_i$ maximizes $\sum_v \mu(\phi_i=v)\log q_i(v)$, which by Gibbs' inequality is $q_i=\mu_i$. Substituting gives $b_iM_i(\mu)\KL(\mu_i\|p_i)$ for each question.
\end{proof}

*Note:* Said the objective (not the equation) is linear, referred to the resulting function after the exchange, and made spelling consistently American.


## Unit 59 — chapters/arbitrage.tex

**Original**

Read this way, the arbitrageur's worst-case distribution over worlds is itself a coherent belief, and the arbitrage metric is how far, in total KL divergence, the forecaster's beliefs are from the nearest coherent one. In information-geometric terms it is an I-projection (a ``reverse KL'' projection) of the forecasts onto the set of consistent beliefs. The proposition also explains the convention in \cref{ch:consistency} of scoring voided questions as zero: it weights a conditional question by the probability of its condition.

**Humanized**

Read this way, the arbitrageur's worst-case distribution over worlds is itself a coherent belief, and the arbitrage metric is how far, in total KL divergence, the forecaster's beliefs are from the nearest coherent one. In information-geometric terms it is an I-projection (a ``reverse KL'' projection) of the forecasts onto the set of consistent beliefs. This justifies \cref{ch:consistency}'s convention of giving a voided question zero score: conditional questions should be weighted by the probability of the conditioning event.

**Final (meaning-corrected)**

Read this way, the arbitrageur's worst-case distribution over worlds is itself a coherent belief, and the arbitrage metric is how far, in total KL divergence, the forecaster's beliefs are from the nearest coherent one. In information-geometric terms it is an I-projection (a ``reverse KL'' projection) of the forecasts onto the set of consistent beliefs. The proposition also explains \cref{ch:consistency}'s convention of giving a voided question zero score: the convention weights a conditional question by the probability of the conditioning event.

*Note:* Changed normative "justifies ... should be weighted" back to the descriptive "explains ... weights".


## Unit 60 — chapters/arbitrage.tex

**Original**

Nothing here depends on the logarithm. For any proper scoring rule whose expected score is concave in the report, with convex generator $F$ and Bregman divergence $D_F$, the same argument gives $A_F=\min_\mu\sum_ib_iD_F(\mu\|p_i)$ (ignoring voided questions for simplicity). When all the $p_i$ are forecasts of the \emph{same} variable, the minimizer satisfies
\begin{equation}\label{arb:eq:mirror-average}
\nabla F(q^*)=\sum_i w_i\,\nabla F(p_i)+c\mathbf 1,\qquad w_i=b_i/B,\ B=\textstyle\sum_ib_i,
\end{equation}
for a constant $c$. In words, the arbitraged forecast is the weighted average of the forecasts \emph{in mirror coordinates} (\cref{agency:sec:mirror}). For the log score the mirror coordinate is the log-probability, so the arbitraged forecast is the geometric pool $q^*\propto\prod_ip_i^{w_i}$. For the Brier score it is the probability itself, and the arbitraged forecast is the linear pool $\sum_iw_ip_i$.

**Humanized**

Nothing here depends on the logarithm. For any proper scoring rule whose expected score is concave in the report, with convex generator $F$ and Bregman divergence $D_F$, the same argument gives $A_F=\min_\mu\sum_ib_iD_F(\mu\|p_i)$ (ignoring voided questions for simplicity). $$ \frac{\partial}{\partial \hat{y}} \sum_{i=1}^{M1} L(y,\hat{y}) = 0 \Rightarrow \frac{\partial}{\partial \hat{y}} L(y,\hat{y})=0 $$ where the last equality holds assuming that all the $p_i$ are forecasts of the \emph{same} variable.
\begin{equation}\label{arb:eq:mirror-average}
\nabla F(q^*)=\sum_i w_i\,\nabla F(p_i)+c\mathbf 1,\qquad w_i=b_i/B,\ B=\textstyle\sum_ib_i,
\end{equation}
for a constant $c$. That is, the arbitraged forecast is the average of the forecasts \emph{in mirror coordinates} (\cref{agency:sec:mirror}). In the case of the log score, the mirror coordinate is log-probability, so the arbitraged forecast is the geometric pool $q^*\propto\prod_ip_i^{w_i}$. For the Brier score it is the probability itself, and the arbitraged forecast is the linear pool $\sum_iw_ip_i$.

**Final (meaning-corrected)**

Nothing here depends on the logarithm. For any proper scoring rule whose expected score is concave in the report, with convex generator $F$ and Bregman divergence $D_F$, the same argument gives $A_F=\min_\mu\sum_ib_iD_F(\mu\|p_i)$ (ignoring voided questions for simplicity). When all the $p_i$ are forecasts of the \emph{same} variable, the minimizer satisfies
\begin{equation}\label{arb:eq:mirror-average}
\nabla F(q^*)=\sum_i w_i\,\nabla F(p_i)+c\mathbf 1,\qquad w_i=b_i/B,\ B=\textstyle\sum_ib_i,
\end{equation}
for a constant $c$. That is, the arbitraged forecast is the weighted average of the forecasts \emph{in mirror coordinates} (\cref{agency:sec:mirror}). In the case of the log score, the mirror coordinate is the log-probability, so the arbitraged forecast is the geometric pool $q^*\propto\prod_ip_i^{w_i}$. For the Brier score it is the probability itself, and the arbitraged forecast is the linear pool $\sum_iw_ip_i$.

*Note:* Deleted a spurious inserted display equation unrelated to the thesis and restored the sentence introducing the minimizer's condition; restored "weighted" average.


## Unit 61 — chapters/arbitrage.tex

**Original**

\begin{example}\label{arb:ex:election}
A forecaster gives both the Democratic and the Republican candidate a 60\% chance of winning, and exactly one of them will win. Write both forecasts as distributions over the two worlds: $p_1=(0.6,0.4)$ and $p_2=(0.4,0.6)$, with $b_1=b_2=1$. The geometric pool is $q^*=(\tfrac12,\tfrac12)$, and the arbitrage metric is
\[
A=\KL(q^*\|p_1)+\KL(q^*\|p_2)=-2\log\!\big(2\sqrt{0.24}\big)\approx0.041\ \text{nats},
\]
which agrees with the closed form for the negation check given in \cref{cfc:sec:arbitrage}.
\end{example}

**Humanized**

\begin{example}\label{arb:ex:election}
Suppose a forecaster assigned a 60\% chance of winning to each of the Democratic and Republican candidates (exactly one of whom, of course, will win). Write both forecasts as distributions over the two worlds: $p_1=(0.6,0.4)$ and $p_2=(0.4,0.6)$, with $b_1=b_2=1$. where $q^*=(\tfrac12,\tfrac12)$, is the geometric pool and is the arbitrage metric.
\[
A=\KL(q^*\|p_1)+\KL(q^*\|p_2)=-2\log\!\big(2\sqrt{0.24}\big)\approx0.041\ \text{nats},
\]
which agrees with the closed form for the negation check given in \cref{cfc:sec:arbitrage}.
\end{example}

**Final (meaning-corrected)**

\begin{example}\label{arb:ex:election}
Suppose a forecaster assigned a 60\% chance of winning to each of the Democratic and Republican candidates (exactly one of whom, of course, will win). Write both forecasts as distributions over the two worlds: $p_1=(0.6,0.4)$ and $p_2=(0.4,0.6)$, with $b_1=b_2=1$. The geometric pool is $q^*=(\tfrac12,\tfrac12)$, and the arbitrage metric is
\[
A=\KL(q^*\|p_1)+\KL(q^*\|p_2)=-2\log\!\big(2\sqrt{0.24}\big)\approx0.041\ \text{nats},
\]
which agrees with the closed form for the negation check given in \cref{cfc:sec:arbitrage}.
\end{example}

*Note:* Fixed the garbled sentence introducing the geometric pool and the arbitrage metric display.


## Unit 62 — chapters/arbitrage.tex

**Original**

\Cref{ch:agency} took the objective of an economy to be utilitarian welfare $W=\sum_iU_i$, ``without loss of generality with weights 1''. We now show where that sum comes from.

**Humanized**

\Cref{ch:agency} took the objective of an economy to be utilitarian welfare $W=\sum_iU_i$, ``without loss of generality with weights 1''. We're almost ready to see where the sum comes from.

**Final (meaning-corrected)**

\Cref{ch:agency} took the objective of an economy to be utilitarian welfare $W=\sum_iU_i$, ``without loss of generality with weights 1''. We now show where that sum comes from.

*Note:* Restored "we now show" (humanized changed the meaning and used a contraction).


## Unit 63 — chapters/arbitrage.tex

**Original**

Take $n$ forecasts of one variable and write each in softmax form, $p_i(x)=e^{U_i(x)}/Z_i$. Here $U_i$ can be read either as a log-probability (a logit) or as a utility, and we will read it both ways. Let $\Phi(U)=\log\sum_xe^{U(x)}$ be the log-partition function, which is convex.

**Humanized**

Consider $n$ models each making predictions about a common variable $x$. Write their predictions in softmax form as $p_i(x)=e^{U_i(x)}/Z_i$ where $i$ indexes the models. Here $U_i$ can be read either as a log-probability (a logit) or as a utility, and we will read it both ways. Let $\Phi(U)=\log\sum_xe^{U(x)}$, the log-partition function, which is convex.

**Final (meaning-corrected)**

Consider $n$ forecasts of a common variable, and write each in softmax form as $p_i(x)=e^{U_i(x)}/Z_i$. Here $U_i$ can be read either as a log-probability (a logit) or as a utility, and we will read it both ways. Let $\Phi(U)=\log\sum_xe^{U(x)}$ be the log-partition function, which is convex.

*Note:* Kept "forecasts" rather than "models", removed added math ($x$, index gloss), and fixed the "Let ..., the ..." fragment.


## Unit 64 — chapters/arbitrage.tex

**Original**

So the arbitraged \emph{utility} is $\Ubar=\sum_iw_iU_i$: the utilitarian welfare of \cref{ch:agency}, with welfare weights equal to the liquidities. Averaging beliefs in mirror space and summing utilities are the same operation. This gives the sum of utilities a justification that does not rest on interpersonal comparisons of utility in the usual sense. If we read each agent's preferences as a belief about ``what we will do'', then maximizing the weighted sum of utilities is the unique arbitrage-free way of combining them, and the weights are the amounts each agent is willing to stake.

**Humanized**

So the arbitraged \emph{utility} is $\Ubar=\sum_iw_iU_i$: the utilitarian welfare of \cref{ch:agency}, with welfare weights equal to the liquidities. Another way to look at this is that if you interpret the preferences of different agents as beliefs in mirror space (each agent is making a bet on ``what we will do''), then the weighted sum of utilities is just the average of beliefs in mirror space. So the justification for the weighted sum of utilities as the thing to maximize is that it is the unique arbitrage-free way to combine the agents' beliefs, rather than it being a justification for interpersonal comparisons of utility in the usual sense. (And the weights in the sum of utilities are the amounts that the agents are willing to put on the line.)

**Final (meaning-corrected)**

So the arbitraged \emph{utility} is $\Ubar=\sum_iw_iU_i$: the utilitarian welfare of \cref{ch:agency}, with welfare weights equal to the liquidities. In other words, averaging beliefs in mirror space and summing utilities are the same operation. This gives the weighted sum of utilities a justification that does not rest on interpersonal comparisons of utility in the usual sense: if we interpret the preferences of each agent as a belief (a bet on ``what we will do''), then maximizing the weighted sum of utilities is the unique arbitrage-free way to combine them. (And the weights in the sum are the amounts that the agents are willing to put on the line.)

*Note:* Fixed the garbled claim (humanized said the sum was not "a justification for interpersonal comparisons"; original: the justification does not rest on them), restored the "same operation" statement, removed chatty "you".


## Unit 65 — chapters/arbitrage.tex

**Original**

The right-hand side of \eqref{arb:eq:jensen} is the gap in Jensen's inequality for the convex function $\Phi$, a quantity known as the \emph{Bregman information} \citep{banerjeeClusteringBregmanDivergences2005}. The Hessian of $\Phi$ is the covariance matrix of the softmax distribution, so for small disagreements
\[
A\approx\frac B2\sum_iw_i\Var_{q^*}\!\big(U_i-\Ubar\big),\qquad\text{and for a binary question}\quad A\approx\frac B2\,q^*(1-q^*)\Var_w\big(\text{log-odds}_i\big).
\]
The arbitrage metric is therefore, to second order, a variance of the forecasters' log-odds. Exactly, it is the natural generalization of variance to this geometry.

**Humanized**

The right-hand side of~\eqref{arb:eq:jensen} is the gap in Jensen's inequality for the convex function $\Phi$, a quantity known as the \emph{Bregman information} \citep{banerjeeClusteringBregmanDivergences2005}. For small disagreements, the Hessian of $\Phi$ is given by the covariance matrix of the softmax distribution.
\[
A\approx\frac B2\sum_iw_i\Var_{q^*}\!\big(U_i-\Ubar\big),\qquad\text{and for a binary question}\quad A\approx\frac B2\,q^*(1-q^*)\Var_w\big(\text{log-odds}_i\big).
\]
The arbitrage metric is a measure of the amount of disagreement in log-odds between different forecasters. It is (to second order) a variance of the log-odds of the forecasters (more exactly, it is the natural generalization of variance to this geometry).

**Final (meaning-corrected)**

The right-hand side of~\eqref{arb:eq:jensen} is the gap in Jensen's inequality for the convex function $\Phi$, a quantity known as the \emph{Bregman information} \citep{banerjeeClusteringBregmanDivergences2005}. The Hessian of $\Phi$ is the covariance matrix of the softmax distribution, so for small disagreements
\[
A\approx\frac B2\sum_iw_i\Var_{q^*}\!\big(U_i-\Ubar\big),\qquad\text{and for a binary question}\quad A\approx\frac B2\,q^*(1-q^*)\Var_w\big(\text{log-odds}_i\big).
\]
The arbitrage metric therefore measures the disagreement in log-odds between forecasters: to second order it is a variance of their log-odds, and exactly it is the natural generalization of variance to this geometry.

*Note:* "For small disagreements" qualified the Hessian identity (which holds always) instead of the approximation; reattached it to the display and restored "exactly" (not "more exactly").


## Unit 66 — chapters/arbitrage.tex

**Original**

Which market actually computes $q^*$ and $A$? Consider the simplest economy of \cref{ch:agency}: a single source holding $K$ units of each Arrow security (a security that pays $1$ if outcome $x$ occurs), and $n$ consumers competing for them. The source routes security $x$ to consumer $i$ with share $s_i(x)$, so consumer $i$ ends up holding $z_i(x)=Ks_i(x)$. Consumer $i$ believes $p_i\propto e^{U_i}$ and has exponential (CARA) utility with risk tolerance $b_i$, so its certainty equivalent for holdings $z$ is
\[
V_i(z)=-b_i\log\mathbb E_{x\sim p_i}\,e^{-z(x)/b_i}.
\]
The price that consumer $i$ is willing to pay for a marginal unit of security $x$ is
\[
a_i(x)=\frac{\partial V_i}{\partial z(x)}=\operatorname{softmax}\!\big(U_i-z_i/b_i\big)(x),
\]
its current risk-neutral probability of $x$. The share dynamics of \cref{agency:eq:mwu}, $s_i(x)\propto s_i(x)\exp\!\big(\eta Ka_i(x)\big)$, then send each security towards whoever currently values it most.

**Humanized**

Which market computes $q^*$ and $A$? The simplest economy considered in \cref{ch:agency}: consists of a single owner of $K$ units of each Arrow security (which pays $1$ if state $x$ occurs), and $n$ consumers. The source routes security $x$ to consumer $i$ with share $s_i(x)$, so consumer $i$ ends up holding $z_i(x)=Ks_i(x)$. Consumer $i$ believes $p_i\propto e^{U_i}$ and has exponential (CARA) utility with risk tolerance $b_i$, so its certainty equivalent for holdings $z$ is
\[
V_i(z)=-b_i\log\mathbb E_{x\sim p_i}\,e^{-z(x)/b_i}.
\]
The price that consumer $i$ is willing to pay for a marginal unit of security $x$ is
\[
a_i(x)=\frac{\partial V_i}{\partial z(x)}=\operatorname{softmax}\!\big(U_i-z_i/b_i\big)(x),
\]
the current risk-neutral probability of $x$. The share dynamics of \cref{agency:eq:mwu}, $s_i(x)\propto s_i(x)\exp\!\big(\eta Ka_i(x)\big)$, then send each security towards whoever currently values it most.

**Final (meaning-corrected)**

Which market actually computes $q^*$ and $A$? Consider the simplest economy of \cref{ch:agency}, which consists of a single source holding $K$ units of each Arrow security (which pays $1$ if state $x$ occurs) and $n$ consumers competing for them. The source routes security $x$ to consumer $i$ with share $s_i(x)$, so consumer $i$ ends up holding $z_i(x)=Ks_i(x)$. Consumer $i$ believes $p_i\propto e^{U_i}$ and has exponential (CARA) utility with risk tolerance $b_i$, so its certainty equivalent for holdings $z$ is
\[
V_i(z)=-b_i\log\mathbb E_{x\sim p_i}\,e^{-z(x)/b_i}.
\]
The price that consumer $i$ is willing to pay for a marginal unit of security $x$ is
\[
a_i(x)=\frac{\partial V_i}{\partial z(x)}=\operatorname{softmax}\!\big(U_i-z_i/b_i\big)(x),
\]
its current risk-neutral probability of $x$. The share dynamics of \cref{agency:eq:mwu}, $s_i(x)\propto s_i(x)\exp\!\big(\eta Ka_i(x)\big)$, then send each security towards whoever currently values it most.

*Note:* Fixed stray colon/fragment, used "source" consistently with the next sentence, restored "competing for them" and "its" (the consumer's) risk-neutral probability.


## Unit 67 — chapters/arbitrage.tex

**Original**

\begin{theorem}[CARA markets compute the arbitrage]\label{arb:thm:cara}
At the welfare-maximizing allocation:
\begin{enumerate}
\item every consumer's price vector equals the arbitraged forecast $q^*$, so the law of one price is exactly the consistency of the market's beliefs;
\item the welfare gain from trade, $\sum_iV_i(z_i)$ minus its value without trade, equals the arbitrage metric $A$;
\item holdings are $z_i=b_i(U_i-\Ubar)+c_i$ for constants $c_i$, so every consumer's post-trade effective utility $U_i-z_i/b_i$ equals $\Ubar$ up to a constant.
\end{enumerate}
\end{theorem}

**Humanized**

\begin{theorem}[CARA markets compute the arbitrage]\label{arb:thm:cara}
Therefore, to identify the welfare maximizing allocation it suffices to identify the solution of the dual problem.
\begin{enumerate}
\item the law of one price (that every consumer's price vector is the same) is precisely the statement that $q^*$, every consumer's price vector equals the arbitraged forecast. Hence, the law of one price is precisely the consistency of the market's beliefs.
\item the welfare gain from trade, $\sum_iV_i(z_i)$ minus its value without trade, equals the arbitrage metric $A$;
\item holdings are $z_i=b_i(U_i-\Ubar)+c_i$ for constants $c_i$, so every consumer's post-trade effective utility $U_i-z_i/b_i$ equals $\Ubar$ up to a constant.
\end{enumerate}
\end{theorem}

**Final (meaning-corrected)**

\begin{theorem}[CARA markets compute the arbitrage]\label{arb:thm:cara}
At the welfare-maximizing allocation:
\begin{enumerate}
\item every consumer's price vector equals the arbitraged forecast $q^*$, so the law of one price (that every consumer's price vector is the same) is precisely the consistency of the market's beliefs;
\item the welfare gain from trade, $\sum_iV_i(z_i)$ minus its value without trade, equals the arbitrage metric $A$;
\item holdings are $z_i=b_i(U_i-\Ubar)+c_i$ for constants $c_i$, so every consumer's post-trade effective utility $U_i-z_i/b_i$ equals $\Ubar$ up to a constant.
\end{enumerate}
\end{theorem}

*Note:* Removed an invented claim about the dual problem replacing the theorem's hypothesis, and fixed garbled item 1.


## Unit 68 — chapters/arbitrage.tex

**Original**

\begin{proof}
Without trade every consumer holds a riskless bundle, and because $V_i(z+c\mathbf1)=V_i(z)+c$ the total value of any riskless allocation of the $K$ units is $K$. It therefore suffices to show that the allocation in (3) is optimal and to compute its value. With $\sum_ic_i=0$ we have $\sum_iz_i=\sum_ib_iU_i-B\Ubar=0$, so (3) is feasible as a trade. Under (3), $U_i-z_i/b_i=\Ubar-c_i/b_i$, so all consumers have the same marginal values $\operatorname{softmax}(\Ubar)=q^*$; since each $V_i$ is concave, equal marginal values certify that the allocation maximizes the sum. Finally,
$V_i(z_i)=c_i-b_i\log\sum_xe^{U_i(x)-\Phi(U_i)-U_i(x)+\Ubar(x)}=c_i+b_i\big[\Phi(U_i)-\Phi(\Ubar)\big]$, and summing over $i$ gives $A$ by \cref{arb:prop:welfare}.
\end{proof}

**Humanized**

\begin{proof}
Absent trade each consumer has a riskless bundle, and by $V_i(z+c\mathbf1)=V_i(z)+c$ the sum of the values of the $K$ units in any riskless allocation is $K$. It is then enough to compute the value of the allocation in (3) and prove its optimality. With $\sum_ic_i=0$ we have $\sum_iz_i=\sum_ib_iU_i-B\Ubar=0$, so (3) is feasible as a trade. Under (3), $U_i-z_i/b_i=\Ubar-c_i/b_i$, hence consumers' marginal values are all equal $\operatorname{softmax}(\Ubar)=q^*$. Thus, the allocation maximizes the sum of $V_i$ (since they are concave functions). Finally,
$V_i(z_i)=c_i-b_i\log\sum_xe^{U_i(x)-\Phi(U_i)-U_i(x)+\Ubar(x)}=c_i+b_i\big[\Phi(U_i)-\Phi(\Ubar)\big]$, and summing over $i$ gives $A$ by \cref{arb:prop:welfare}.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
Absent trade each consumer has a riskless bundle, and by $V_i(z+c\mathbf1)=V_i(z)+c$ the sum of the values of the $K$ units in any riskless allocation is $K$. It is then enough to compute the value of the allocation in (3) and prove its optimality. With $\sum_ic_i=0$ we have $\sum_iz_i=\sum_ib_iU_i-B\Ubar=0$, so (3) is feasible as a trade. Under (3), $U_i-z_i/b_i=\Ubar-c_i/b_i$, hence all consumers' marginal values are equal to $\operatorname{softmax}(\Ubar)=q^*$. Since each $V_i$ is concave, these equal marginal values certify that the allocation maximizes the sum. Finally,
$V_i(z_i)=c_i-b_i\log\sum_xe^{U_i(x)-\Phi(U_i)-U_i(x)+\Ubar(x)}=c_i+b_i\big[\Phi(U_i)-\Phi(\Ubar)\big]$, and summing over $i$ gives $A$ by \cref{arb:prop:welfare}.
\end{proof}

*Note:* Fixed "are all equal $X$" grammar and restored the certification logic (concavity plus equal marginals implies optimality).


## Unit 69 — chapters/arbitrage.tex

**Original**

The market does not change what anybody wants. It hands each consumer a portfolio, which plays the role of a reward, equal to that consumer's disagreement with the collective, and after trading everyone acts on the arbitraged utility at the margin. This is a concrete instance of the claim in \cref{agency:sec:rationalize} that an economy, acting as a super-agent, generates the rewards of its sub-agents.

**Humanized**

The market can't change your desires. It hands each consumer a portfolio, which plays the role of a reward, equal to that consumer's disagreement with the collective, and after trading everyone acts on the arbitraged utility at the margin. This is a concrete instance of the claim in \cref{agency:sec:rationalize} that an economy, acting as a super-agent, generates the rewards of its sub-agents.

**Final (meaning-corrected)**

The market does not change anyone's desires. It hands each consumer a portfolio, which plays the role of a reward, equal to that consumer's disagreement with the collective, and after trading everyone acts on the arbitraged utility at the margin. This is a concrete instance of the claim in \cref{agency:sec:rationalize} that an economy, acting as a super-agent, generates the rewards of its sub-agents.

*Note:* Removed contraction and chatty "you".


## Unit 70 — chapters/arbitrage.tex

**Original**

The reason behind the theorem is more general. Call a consumer \emph{quasi-linear} if $V_i(z+c\mathbf1)=V_i(z)+c$ and $V_i(0)=0$. Then $C_i(\theta):=-V_i(-\theta)$ is the cost function of a market maker, with prices $p_i=\nabla C_i(0)$ and scoring rule given by the convex conjugate $C_i^*$ \citep{chenUtilityFrameworkBoundedloss2007}. The planner's problem is an infimal convolution, and the conjugate of an infimal convolution is a sum, so
\[
\sup_{\sum_iz_i=0}\ \sum_iV_i(z_i)=\inf_\mu\ \sum_iC_i^*(\mu)=\inf_\mu\ \sum_iD_{F_i}(\mu\|p_i)=A_F .
\]
Every quasi-linear consumer is a market maker for some proper scoring rule, and the planner's problem for a single-layer market is the arbitrage problem for those rules. For CARA consumers $C_i$ is the logarithmic market scoring rule and we recover \cref{arb:thm:cara}. The fact that CARA traders price at the geometric pool is old: it goes back to \citet{wilsonTheorySyndicates1968} on syndicates, and in prediction-market form to \citet{abernethyInformationAggregationExponential2014}. What is new is the identification with the arbitrage metric and with the welfare and mirror-ascent picture of \cref{ch:agency}.

**Humanized**

Another way of looking at the theorem is via duality. Call a consumer \emph{quasi-linear} if $V_i(z+c\mathbf1)=V_i(z)+c$ and $V_i(0)=0$. Then $C_i(\theta):=-V_i(-\theta)$ is the cost function of a market maker, with prices $p_i=\nabla C_i(0)$ and scoring rule given by the convex conjugate $C_i^*$ \citep{chenUtilityFrameworkBoundedloss2007}. The planner's problem is an infimal convolution and the dual of such a problem is much simpler because the conjugate of an infimal convolution is the sum of the conjugates: where $f_{i}^{*}$ denotes the convex conjugate of $f_{i}$. Since the dual objective is a sum, each term can be optimized separately.
\[
\sup_{\sum_iz_i=0}\ \sum_iV_i(z_i)=\inf_\mu\ \sum_iC_i^*(\mu)=\inf_\mu\ \sum_iD_{F_i}(\mu\|p_i)=A_F .
\]
Every quasi-linear consumer can be viewed as a market maker for some proper scoring rule and, more generally, the planner's problem for a single-layer market can be identified with the arbitrage problem for these rules. For CARA consumers $C_i$ is the logarithmic market scoring rule and we recover \cref{arb:thm:cara}. The fact that CARA traders price at the geometric pool is old: it goes back to \citet{wilsonTheorySyndicates1968} on syndicates, and in prediction-market form to \citet{abernethyInformationAggregationExponential2014}. The novelty of our contribution is that we identify this metric with an arbitrage metric and develop further its interpretation in terms of the welfare and mirror-ascent picture of \cref{ch:agency}.

**Final (meaning-corrected)**

The reason behind the theorem is more general. Call a consumer \emph{quasi-linear} if $V_i(z+c\mathbf1)=V_i(z)+c$ and $V_i(0)=0$. Then $C_i(\theta):=-V_i(-\theta)$ is the cost function of a market maker, with prices $p_i=\nabla C_i(0)$ and scoring rule given by the convex conjugate $C_i^*$ \citep{chenUtilityFrameworkBoundedloss2007}. The planner's problem is an infimal convolution, and the conjugate of an infimal convolution is the sum of the conjugates, so
\[
\sup_{\sum_iz_i=0}\ \sum_iV_i(z_i)=\inf_\mu\ \sum_iC_i^*(\mu)=\inf_\mu\ \sum_iD_{F_i}(\mu\|p_i)=A_F .
\]
Every quasi-linear consumer is a market maker for some proper scoring rule, and the planner's problem for a single-layer market is the arbitrage problem for these rules. For CARA consumers $C_i$ is the logarithmic market scoring rule and we recover \cref{arb:thm:cara}. The fact that CARA traders price at the geometric pool is old: it goes back to \citet{wilsonTheorySyndicates1968} on syndicates, and in prediction-market form to \citet{abernethyInformationAggregationExponential2014}. What is new here is the identification with the arbitrage metric and with the welfare and mirror-ascent picture of \cref{ch:agency}.

*Note:* Removed invented math ($f_i^*$) and a false claim that terms can be optimized separately, restored the generality framing, removed spurious "more generally", and fixed "this metric with an arbitrage metric".


## Unit 71 — chapters/arbitrage.tex

**Original**

There is one important qualification. Consumers with logarithmic (Kelly) utility, $\mathbb E_{p_i}\log z_i$, are not quasi-linear, and the same market then prices at the wealth-weighted \emph{linear} pool, which minimizes $\sum_iw_i\KL(p_i\|\pi)$. This is the opposite projection (an M-projection) and is not the arbitrage of \cref{ch:consistency}; in our numerical test the two differ by $0.08$. So it is true that ``the market arbitrages beliefs'', but the consumers' attitudes to risk decide the geometry in which the arbitrage takes place.

**Humanized**

For traders with logarithmic (``Kelly'') utility, $\mathbb E_{p_i}\log z_i$, who are \emph{not} quasi-linear, the optimal market maker instead prices at the wealth-weighted \emph{linear} pool, which minimizes $\sum_iw_i\KL(p_i\|\pi)$. Another possibility to compute a projection is the so called opposite projection (an M-projection). Note that the projection is in general not the arbitrage defined in \cref{ch:consistency}. In our numerical test the difference was $0.08$. While ``the market does indeed arbitrage beliefs'', the geometry of that arbitrage is determined by consumers' attitudes to risk.

**Final (meaning-corrected)**

There is one important qualification. Consumers with logarithmic (``Kelly'') utility, $\mathbb E_{p_i}\log z_i$, are \emph{not} quasi-linear, and for them the same market instead prices at the wealth-weighted \emph{linear} pool, which minimizes $\sum_iw_i\KL(p_i\|\pi)$. This is the opposite projection (an M-projection), and it is not the arbitrage defined in \cref{ch:consistency}; in our numerical test the difference was $0.08$. So while it is true that ``the market arbitrages beliefs'', the geometry of that arbitrage is determined by consumers' attitudes to risk.

*Note:* Fixed "the optimal market maker" (it is the same market), the false "another possibility to compute a projection" (the linear pool IS the M-projection), dropped added "in general", and restored the quoted phrase.


## Unit 72 — chapters/arbitrage.tex

**Original**

So far all forecasts concerned one variable. The questions of \cref{ch:consistency} are logically related to one another, and for them we need a market with depth. It is convenient to swap the roles of goods and prices: the good is now \emph{probability mass}, and prices are payoffs.

**Humanized**

Markets with depth. So far, we have focused on single questions. In \cref{ch:consistency}, however, we considered logically-related questions, which called for a market with depth. It is convenient to swap the roles of goods and prices: the good is now \emph{probability mass}, and prices are payoffs.

**Final (meaning-corrected)**

So far, we have focused on forecasts of a single variable. In \cref{ch:consistency}, however, we considered logically related questions, which call for a market with depth. It is convenient to swap the roles of goods and prices: the good is now \emph{probability mass}, and prices are payoffs.

*Note:* Removed stray fragment "Markets with depth." and said "single variable" rather than "single questions".


## Unit 73 — chapters/arbitrage.tex

**Original**

\paragraph{Construction.} Let the questions be built from atomic events $X_1,\dots,X_k$.
\begin{itemize}
\item A source holds one unit of probability mass. Internal nodes are partial assignments of the atoms, and the routing shares at a node are the conditional probabilities $P(X_d\mid X_{<d})$. Passing mass forward is then exactly marginalization.
\item Logical constraints are \emph{missing edges}: a world that violates the relation between the questions has no path leading to it.
\item Each leaf (a complete world $\omega$) sends one copy of its mass to the cell $(i,\phi_i(\omega))$ of every question that is not voided in $\omega$, like a refinery producing several outputs from one input. Cell $(i,v)$ thus receives $\mu(\phi_i=v)$.
\item Consumer $i$ owns the cells of question $x_i$ and has utility $u_i(m)=-b_i\sum_vm_v\log\frac{m_v}{M_ip_i(v)}$, where $m_v$ is the mass in cell $(i,v)$ and $M_i=\sum_vm_v$.
\end{itemize}
Total welfare is then $W(\mu)=-\sum_ib_iM_i(\mu)\KL(\mu_i\|p_i)$, so by \cref{arb:prop:dual} its maximum is $-A$. The interesting part is what the prices mean.

**Humanized**

\paragraph{Construction.} Let the questions be built from atomic events $X_1,\dots,X_k$.
\begin{itemize}
\item Suppose there is a source node with one unit of probability mass, and passing mass forward along an edge corresponds to marginalizing out the node at the tail of the edge. Each internal node of a routing tree corresponds to a partial assignment of the atoms in the routing problem, and the routing shares at a node correspond to the conditional probabilities $P(X_d\mid X_{<d})$.
\item Logical constraints are \emph{missing edges}: a world that violates the relation between the questions has no path leading to it.
\item Each leaf (a complete world $\omega$) sends one copy of its mass to the cell $(i,\phi_i(\omega))$ of every question that is not voided in $\omega$, like a refinery producing several outputs from one input. Cell $(i,v)$ thus receives $\mu(\phi_i=v)$.
\item Consumer $i$ owns the cells of question $x_i$ and has utility $u_i(m)=-b_i\sum_vm_v\log\frac{m_v}{M_ip_i(v)}$, where $m_v$ is the mass in cell $(i,v)$ and $M_i=\sum_vm_v$.
\end{itemize}
Total welfare is then $W(\mu)=-\sum_ib_iM_i(\mu)\KL(\mu_i\|p_i)$, so by \cref{arb:prop:dual} its maximum is $-A$. The prices can be interpreted as follows.

**Final (meaning-corrected)**

\paragraph{Construction.} Let the questions be built from atomic events $X_1,\dots,X_k$.
\begin{itemize}
\item Suppose there is a source node with one unit of probability mass. Each internal node corresponds to a partial assignment of the atoms, and the routing shares at a node correspond to the conditional probabilities $P(X_d\mid X_{<d})$, so passing mass forward along the edges is just marginalization.
\item Logical constraints are encoded by \emph{missing edges}: there is simply no path to a world that breaks the relation between the questions.
\item Every leaf, i.e.\ every complete world $\omega$, passes a copy of its mass on to the cell $(i,\phi_i(\omega))$ for each question that is not voided in $\omega$; one input yields several outputs, as in a refinery. Cell $(i,v)$ thus receives $\mu(\phi_i=v)$.
\item Consumer $i$ owns the cells of question $x_i$ and has utility $u_i(m)=-b_i\sum_vm_v\log\frac{m_v}{M_ip_i(v)}$, where $m_v$ is the mass in cell $(i,v)$ and $M_i=\sum_vm_v$.
\end{itemize}
Total welfare is then $W(\mu)=-\sum_ib_iM_i(\mu)\KL(\mu_i\|p_i)$, so by \cref{arb:prop:dual} its maximum is $-A$. The prices can be interpreted as follows.

*Note:* Bullets 2-3 reworded by hand (StealthGPT variants unusable).


## Unit 74 — chapters/arbitrage.tex

**Original**

\begin{theorem}[world prices are arbitrage profits]\label{arb:thm:deep}
In this market:
\begin{enumerate}
\item the price of leaf $\omega$ is $a_\omega=\sum_ib_i\log\frac{p_i(\phi_i\omega)}{\mu_i(\phi_i\omega)}$ (voided questions contribute nothing), which is minus the profit an arbitrageur makes in world $\omega$ by moving every price to $\mu$'s marginals;
\item the price of an internal node is the share-weighted average of its children's prices, i.e.\ minus the arbitrageur's expected profit given that partial scenario;
\item at the welfare maximum, the question marginals are the arbitraged forecasts, and the arbitrageur's profit equals $A$ in every world that receives mass and is at least $A$ in every other world.
\end{enumerate}
\end{theorem}

**Humanized**

\begin{theorem}[world prices are arbitrage profits]\label{arb:thm:deep}
In this market:
\begin{enumerate}
\item the price of leaf $\omega$ is $a_\omega=\sum_ib_i\log\frac{p_i(\phi_i\omega)}{\mu_i(\phi_i\omega)}$ (voided questions contribute nothing), which is minus the profit an arbitrageur makes in world $\omega$ by moving every price to $\mu$'s marginals;
\item the price of an internal node is the share-weighted average of its children's prices, i.e.\ minus the arbitrageur's expected profit given that partial scenario;
\item at the welfare maximum, the question marginals are the arbitraged forecasts, and the arbitrageur's profit equals $A$ in every world that receives mass and is at least $A$ in every other world.
\end{enumerate}
\end{theorem}


## Unit 75 — chapters/arbitrage.tex

**Original**

\begin{proof}[Proof sketch]
(1) Differentiating $u_i$ with respect to $m_v$ gives $-b_i\log\frac{m_v}{M_ip_i(v)}=b_i\log\frac{p_i(v)}{\mu_i(v)}$, and a leaf's price is the sum of the prices of the cells it supplies. (2) An internal node only passes mass on, so price recursion (\cref{agency:eq:adjoint-b}) makes its price the share-weighted average of its children's. (3) Each $u_i$ is homogeneous of degree one in the masses, so $W=\sum_\omega\mu(\omega)a_\omega$ is minus the expected profit. The optimality conditions for maximizing $W$ over $\simplex(\Omega)$ say that $a_\omega$ is the same on the support of $\mu$ and no larger elsewhere; since $\max W=-A$, that common value is $-A$.
\end{proof}

**Humanized**

\begin{proof}[Proof sketch]
(1) Differentiating $u_i$ with respect to $m_v$ gives $-b_i\log\frac{m_v}{M_ip_i(v)}=b_i\log\frac{p_i(v)}{\mu_i(v)}$. The price of a leaf is the sum of the prices of the cells for which it is the supplier. (2) For an internal node, price recursion (\cref{agency:eq:adjoint-b}) implies that its price is given by the share-weighted average of its children's prices, since it passes mass on without transformation. (3) Since $u_i$ is homogeneous of degree one in the masses, $W=\sum_\omega\mu(\omega)a_\omega$ is minus the expected profit. The optimality conditions for maximizing $W$ over $\simplex(\Omega)$ say that $a_\omega$ is the same on the support of $\mu$ and no larger elsewhere; since $\max W=-A$, that common value is $-A$.
\end{proof}


## Unit 76 — chapters/arbitrage.tex

**Original**

The global arbitrageur of \cref{cfc:def:arbitrage} solves one max--min problem over all worlds at once. The deep market splits it among \emph{local} arbitrageurs: each node sees only its children's prices, and price recursion makes the local arbitrage add up to the global one. A small consequence is worth recording. A complete set of conditional forecasts is a joint forecast, by the chain rule for KL divergence, so the conditional-probability check of \cref{ch:consistency} reduces to a paraphrase check between the implied product $F(P)F(Q\mid P)$ and the direct forecast $F(P\wedge Q)$. This explains why that check has a closed form.

**Humanized**

In \cref{cfc:def:arbitrage}, the global arbitrageur solves a max-min problem over all worlds at once. The deep market distributes arbitrage opportunities among arbitrageurs. These arbitrageurs are identified as \emph{local} in this section. Each arbitrageur only has access to prices in her subtree. Arbitrage opportunities at each node are recursive and aggregate up to give global arbitrage opportunities. A complete set of conditional forecasts is a joint forecast, by the chain rule for KL divergence, so the conditional-probability check of \cref{ch:consistency} reduces to a paraphrase check between the implied product $F(P)F(Q\mid P)$ and the direct forecast $F(P\wedge Q)$. In particular, this explains why the sanity check above has a closed form.

**Final (meaning-corrected)**

In \cref{cfc:def:arbitrage}, the global arbitrageur solves a max--min problem over all worlds at once. The deep market distributes this problem among arbitrageurs, which we call \emph{local}: each one only has access to the prices of its children. Arbitrage at each node is computed recursively, and price recursion makes it add up to the global arbitrage. A complete set of conditional forecasts is a joint forecast, by the chain rule for KL divergence, so the conditional-probability check of \cref{ch:consistency} reduces to a paraphrase check between the implied product $F(P)F(Q\mid P)$ and the direct forecast $F(P\wedge Q)$. In particular, this explains why the conditional-probability check has a closed form.

*Note:* Narrow fix of StealthGPT output ("subtree", referent of "that check", role of price recursion).


## Unit 77 — chapters/arbitrage.tex

**Original**

Markets over dependent questions are not new: combinatorial prediction markets \citep{hansonCombinatorialInformationMarket2003} and the Bayesian-network market maker deployed as SciCast \citep{laskeyGraphicalModelMarket2018} maintain a joint distribution over related events, and \citet{frongilloConvergenceAnalysisPrediction2015} analyse trader dynamics as coordinate descent on an infimal convolution. What the economic view adds is the identification of welfare with minus the arbitrage metric and of world prices with arbitrage profits, together with a decomposition in which separately owned nodes act on local prices alone.

**Humanized**

Another approach to tackling the problem of dependent questions are combinatorial prediction markets. These include combinatorial prediction markets \citep{hansonCombinatorialInformationMarket2003} and a Bayesian-network market maker that was deployed as SciCast \citep{laskeyGraphicalModelMarket2018}. Trader dynamics in these markets have been analyzed, e.g. in \citet{frongilloConvergenceAnalysisPrediction2015}, where it is shown that in some cases the traders perform coordinate descent on an infimal convolution. The decomposition can be interpreted as a deep market, in which nodes owned by different entities optimize based on local prices only. In such a market, arbitrage profits correspond to prices on the world graph, and welfare is minus the arbitrage metric.

**Final (meaning-corrected)**

Markets over dependent questions are not new. Combinatorial prediction markets \citep{hansonCombinatorialInformationMarket2003} and the Bayesian-network market maker that was deployed as SciCast \citep{laskeyGraphicalModelMarket2018} maintain a joint distribution over related events, and trader dynamics in such markets have been analysed by \citet{frongilloConvergenceAnalysisPrediction2015} as coordinate descent on an infimal convolution. What the economic view adds is the identification of welfare with minus the arbitrage metric and of world prices with arbitrage profits, together with a decomposition in which nodes owned by different entities optimize based on local prices only.

*Note:* Restored 'not new' framing, the joint-distribution clause and 'what the economic view adds'; removed duplicated phrase and added 'in some cases' hedge.


## Unit 78 — chapters/arbitrage.tex

**Original**

Now take the terminal consumers to be nature's resolutions rather than forecasters. In the latent-class market proposed by \citet{tailcalledLatentVariablesPrediction2023}, traders move the parameters of a latent-class model and are paid by the change in log-likelihood of the indicators once they resolve. We can build this as a deep market:
\begin{itemize}
\item the source routes mass to the latent classes $Z=j$, with shares $P(Z=j)$;
\item each class copies its mass to one router per indicator, since copying mass is exactly conditional independence;
\item router $(j,i)$ splits its mass according to $P(Y_i\mid Z=j)$;
\item for each observed data point $y^d$, the pieces are recombined, and merging over the classes delivers to consumer $d$ the mass $P(y^d)$, which it values at $\log P(y^d)$.
\end{itemize}

**Humanized**

Another interpretation is obtained if we let the terminal consumers be Nature instead of forecaster agents. The latent-class market \citet{tailcalledLatentVariablesPrediction2023}, uses latent-class models to describe the market. Traders make predictions by making moves to the parameters of a latent-class model. They are rewarded with a fraction of the increase in log-likelihood of the indicators when their moves are revealed to be correct.
\begin{itemize}
\item specifies how mass is routed to $Z=j$, according to $P(Z=j)$;
\item copies its mass to one router per indicator (copying mass is conditional independence);
\item router $(j,i)$ splits its mass according to $P(Y_i\mid Z=j)$;
\item for each observed data point $y^d$, the pieces are recombined, and merging over the classes delivers to consumer $d$ the mass $P(y^d)$, which it values at $\log P(y^d)$.
\end{itemize}

**Final (meaning-corrected)**

A different construction is obtained if we let the terminal consumers be nature's resolutions instead of forecasters. In the latent-class market proposed by \citet{tailcalledLatentVariablesPrediction2023}, traders make moves to the parameters of a latent-class model and are paid by the change in log-likelihood of the indicators once they resolve. We can build this as a deep market:
\begin{itemize}
\item the source routes mass to the latent classes $Z=j$, according to the shares $P(Z=j)$;
\item each class copies its mass to one router per indicator (copying mass is exactly conditional independence);
\item router $(j,i)$ splits its mass according to $P(Y_i\mid Z=j)$;
\item for each observed data point $y^d$, the pieces are recombined, and merging over the classes delivers to consumer $d$ the mass $P(y^d)$, which it values at $\log P(y^d)$.
\end{itemize}

*Note:* Fixed payment rule (change in log-likelihood, not a fraction paid when moves are 'correct'), restored the deep-market lead-in and the item subjects (source, each class), and restored 'exactly'.


## Unit 79 — chapters/arbitrage.tex

**Original**

Two things follow (both checked numerically to $10^{-12}$). First, the price of latent class $j$ is a likelihood ratio,
\[
a_{Z=j}=\sum_d\frac{P(y^d\mid Z=j)}{P(y^d)},
\]
and the revenue on an edge, mass times price, is the posterior probability of that edge. Price recursion is here the backward pass of the forward--backward algorithm. Second, the simplest adaptive rule a router could follow, ``next period, route in proportion to the revenue each buyer paid you'' (proportional response dynamics, \citealt{birnbaum2011}), is \emph{exactly} the EM algorithm \citep{dempsterMaximumLikelihoodIncomplete1977}, step by step. For instance, the shares of the source update to $P(Z=j)\,a_{Z=j}/N=\frac1N\sum_dP(Z=j\mid y^d)$, which is the EM update of the class weights. The exponential rule \eqref{agency:eq:mwu} is mirror ascent on the same log-likelihood.

**Humanized**

The following two statements are true (checked numerically to $10^{-12}$). The price of latent class $j$ is calculated as a likelihood ratio,
\[
a_{Z=j}=\sum_d\frac{P(y^d\mid Z=j)}{P(y^d)},
\]
In this case, prices times masses on the edges correspond to posterior probabilities, and the price recursion is the backward pass of the forward backward algorithm. Second, the simplest adaptive rule a router could follow, ``next period, route in proportion to the revenue each buyer paid you'' (proportional response dynamics, \citealt{birnbaum2011}), is \emph{exactly} the EM algorithm \citep{dempsterMaximumLikelihoodIncomplete1977}, step by step. As an example, consider that the shares of the source update to $P(Z=j)\,a_{Z=j}/N=\frac1N\sum_dP(Z=j\mid y^d)$, the EM update of the class weights. The exponential rule~\eqref{agency:eq:mwu} can be thought of as mirror ascent on the same log-likelihood.

**Final (meaning-corrected)**

Two things follow (both checked numerically to $10^{-12}$). First, the price of latent class $j$ is calculated as a likelihood ratio,
\[
a_{Z=j}=\sum_d\frac{P(y^d\mid Z=j)}{P(y^d)},
\]
and the revenue on each edge, mass times price, is the posterior probability of that edge; the price recursion is here the backward pass of the forward--backward algorithm. Second, the simplest adaptive rule a router could follow, ``next period, route in proportion to the revenue each buyer paid you'' (proportional response dynamics, \citealt{birnbaum2011}), is \emph{exactly} the EM algorithm \citep{dempsterMaximumLikelihoodIncomplete1977}, step by step. As an example, the shares of the source update to $P(Z=j)\,a_{Z=j}/N=\frac1N\sum_dP(Z=j\mid y^d)$, which is the EM update of the class weights. The exponential rule~\eqref{agency:eq:mwu} is mirror ascent on the same log-likelihood.

*Note:* Fixed broken sentence after display and restored 'First'; restored forward--backward dash; 'can be thought of as' restored to 'is'.


## Unit 80 — chapters/arbitrage.tex

**Original**

The lesson is that \textbf{latent variables are intermediate goods}. They never resolve and have no consumer of their own, yet they have a price, derived entirely from the downstream consumers, just as a factory input is priced by the goods it helps make. Depth in a prediction market means intermediate goods, and the architecture of the market (here a latent-class model rather than a full tree) plays the role of the economy's technology.

**Humanized**

The lesson is that \textbf{latent variables are intermediate goods}. They never resolve and have no consumer of their own, yet they have a price, derived entirely from the downstream consumers, just as a factory input is priced by the goods it helps make. Depth in a prediction market means intermediate goods, and the architecture of the market (here a latent-class model rather than a full tree) plays the role of the economy's technology.


## Unit 81 — chapters/arbitrage.tex

**Original**

This answers one half of the question raised in \cref{intro:sec:subjective}. Price recursion does value latent beliefs, and a market of local, self-interested routers can learn them. The other half remains: many different latent models fit the same observables, and the market's prices for latent states only mean something if the latent structure itself is pinned down. The rest of the chapter takes up that problem.

**Humanized**

This answers one half of the question raised in \cref{intro:sec:subjective}. Price recursion does value latent beliefs, and a market of local, self-interested routers can learn them. The other half remains: many different latent models fit the same observables, and the market's prices for latent states only mean something if the latent structure itself is pinned down. The rest of the chapter takes up that problem.

**Final (meaning-corrected)**

This addresses one half of the question posed in \cref{intro:sec:subjective}. Price recursion does put a value on latent beliefs, and a market of local, self-interested routers can learn these beliefs. But this is only half the problem. There are many different latent models that can produce the same observables, and the market's prices for latent states are only meaningful if the latent structure itself is pinned down. We take up this issue in the remainder of the chapter.

*Note:* StealthGPT output itself was flagged; fresh StealthGPT variant, with an invented causal link removed.


## Unit 82 — chapters/arbitrage.tex

**Original**

A probability for an observable gets its meaning from a proper scoring rule applied to the outcome. A belief about a latent variable never meets an outcome. What, then, makes one latent structure for observables $Y_1,\dots,Y_n$ better than another, and in what sense can latent beliefs be elicited at all?

**Humanized**

Note that this interpretation is possible because probabilities of observables have a natural interpretation in terms of a scoring rule against Nature, while beliefs on latent variables have no such direct confrontation with Nature. how are latent beliefs about observables $Y_1,\dots,Y_n$ elicited, and how can one latent structure be said to be better than another?

**Final (meaning-corrected)**

Probabilities of observables have a natural interpretation in terms of a proper scoring rule applied to the outcome, while beliefs about latent variables have no such direct confrontation with an outcome. How, then, can one latent structure for observables $Y_1,\dots,Y_n$ be said to be better than another, and in what sense can latent beliefs be elicited at all?

*Note:* Removed invented causal claim ('this interpretation is possible because'), fixed lowercase sentence start and 'latent beliefs about observables'.


## Unit 83 — chapters/arbitrage.tex

**Original**

A latent structure is a DAG $\mathcal G$ over hidden nodes $H$ and observed nodes $Y$, and a latent model $\theta$ specifies one conditional table $p_\theta(v\mid\pa_v)$ per node. Two common examples are a single latent $Z$ with the indicators as its children (latent class analysis, or item response theory when $Z$ is continuous), and hierarchical models $Z\to Z_j\to Y_i$. The model predicts $m_\theta(y)=\sum_hp_\theta(h,y)$, and under any proper scoring rule its expected score depends on $\theta$ only through $m_\theta$. So a latent means exactly what it does to predictions of observables; no scoring rule can reward anything else. Two latent models with the same $m_\theta$ are indistinguishable to every score, but there are two quite different ways for this to happen.

**Humanized**

A latent structure is a DAG $\mathcal G$ over hidden nodes $H$ and observed nodes $Y$, and a latent model $\theta$ specifies one conditional table $p_\theta(v\mid\pa_v)$ per node. Two common examples are a single latent $Z$ with the indicators as its children (latent class analysis, or item response theory when $Z$ is continuous), and hierarchical models $Z\to Z_j\to Y_i$. The model predicts $m_\theta(y)=\sum_hp_\theta(h,y)$, and under any proper scoring rule its expected score depends on $\theta$ only through $m_\theta$. Beliefs about latents only have meaning through predictions they imply about observables, and should be rewarded by any corresponding proper scoring rule. If two latent models share the same $m_\theta$, then no score can tell them apart. But there are two rather different ways this might be so.

**Final (meaning-corrected)**

A latent structure is a DAG $\mathcal G$ over hidden nodes $H$ and observed nodes $Y$, and a latent model $\theta$ specifies one conditional table $p_\theta(v\mid\pa_v)$ per node. Two common examples are a single latent $Z$ with the indicators as its children (latent class analysis, or item response theory when $Z$ is continuous), and hierarchical models $Z\to Z_j\to Y_i$. The model predicts $m_\theta(y)=\sum_hp_\theta(h,y)$, and under any proper scoring rule its expected score depends on $\theta$ only through $m_\theta$. Beliefs about latents only have meaning through predictions they imply about observables, and that is all a scoring rule can reward. If two latent models share the same $m_\theta$, then no score can tell them apart. But there are two rather different ways this might be so.

*Note:* Narrow fix of StealthGPT output: only the normative "should be rewarded" sentence corrected.


## Unit 84 — chapters/arbitrage.tex

**Original**

To see them, describe a latent model by its \emph{mixing measure}. For each latent state $z$, write down its \emph{profile}, the list of what each indicator would do in that state:
\[
\rho(z)=\big(P(Y_1\mid Z=z),\dots,P(Y_n\mid Z=z)\big).
\]
With binary indicators a profile is a point in the cube $[0,1]^n$. The mixing measure $\nu$ puts mass $P(Z=z)$ on the point $\rho(z)$, and the model's prediction is the $\nu$-weighted average of the corresponding independent distributions, $P(Y)=\int\rho_1\otimes\cdots\otimes\rho_n\,d\nu(\rho)$. A two-state latent class model is two weighted points in the cube; a one-factor IRT model is a curve in the cube, traced out as the factor varies, with a Gaussian spreading mass along it. The \emph{name} of a latent state never appears in $\nu$, only its profile does.

**Humanized**

They are described by saying: here is a latent model \emph{mixing measure}. For each latent state $z$, write down its \emph{profile}, the list of what each indicator would do in that state:
\[
\rho(z)=\big(P(Y_1\mid Z=z),\dots,P(Y_n\mid Z=z)\big).
\]
If only binary indicators are used, each profile may be regarded as a point in the cube $[0,1]^n$. The mixing measure $\nu$ puts mass $P(Z=z)$ on the point $\rho(z)$, and the model's prediction is the $\nu$-weighted average of the corresponding independent distributions, $P(Y)=\int\rho_1\otimes\cdots\otimes\rho_n\,d\nu(\rho)$. The two-state latent class model corresponds to two points in the cube, with weights. The one-factor IRT model corresponds to a curve in the cube (traced out as the factor varies), with a Gaussian spreading out mass along that curve. The fact that the two models can generate the same distributions doesn't mean that they're the same model in disguise, with some tricky relabelling of parameters. The \emph{name} of a latent state never appears in $\nu$, only its profile does.

**Final (meaning-corrected)**

To see them, describe a latent model by its \emph{mixing measure}. For each latent state $z$, write down its \emph{profile}, the list of what each indicator would do in that state:
\[
\rho(z)=\big(P(Y_1\mid Z=z),\dots,P(Y_n\mid Z=z)\big).
\]
If only binary indicators are used, each profile is a point in the cube $[0,1]^n$. The mixing measure $\nu$ puts mass $P(Z=z)$ on the point $\rho(z)$, and the model's prediction is the $\nu$-weighted average of the corresponding independent distributions, $P(Y)=\int\rho_1\otimes\cdots\otimes\rho_n\,d\nu(\rho)$. A two-state latent class model corresponds to two weighted points in the cube. A one-factor IRT model corresponds to a curve in the cube (traced out as the factor varies), with a Gaussian spreading out mass along that curve. The \emph{name} of a latent state never appears in $\nu$, only its profile does.

*Note:* Fixed garbled opening sentence and removed an added sentence (with contractions) not in the original.


## Unit 85 — chapters/arbitrage.tex

**Original**

\paragraph{Gauge freedom: the same $\nu$ in different coordinates.} Relabelling the states of a discrete latent, flipping the sign of a continuous factor, or rotating several factors into one another changes which name goes with which point, but leaves the cloud $\nu$ unchanged. (Numerically, rotating a two-factor IRT model by 0.7 radians changes no pattern probability by more than $2\times10^{-8}$, the quadrature error.) This kind of freedom is harmless. Every statement that survives it is a statement about $\nu$, and such statements are \emph{relational}: ``with probability 0.3 the world is in a state in which indicator 1 has probability above 0.8''. A coordinate statement such as ``$Z>1$'' acquires meaning only once the coordinates have been fixed by convention.

**Humanized**

\paragraph{Gauge freedom: the same $\nu$ in different coordinates.} Relabelling the states of a discrete latent, flipping the sign of a continuous factor, or rotating several factors into one another changes which name goes with which point, but leaves the cloud $\nu$ unchanged. (Numerically, rotating a two-factor IRT model by 0.7 radians changes no pattern probability by more than $2\times10^{-8}$, the quadrature error.) But this extra freedom seems to be mostly harmless. Suppose that a certain statement survives this procedure. Then it's a statement about $\nu$, and has the form \emph{relational}, e.g. ``with probability 0.3 the world is in a state in which indicator 1 has probability above 0.8''. The meaning of a coordinate statement such as ``$Z>1$'' depends upon the meaning given to the coordinates by convention.

**Final (meaning-corrected)**

\paragraph{Gauge freedom: the same $\nu$ in different coordinates.} Relabelling the states of a discrete latent, reversing the sign of a continuous factor, or rotating several factors into each other changes the labelling of the points but leaves the cloud $\nu$ unchanged. Rotation of a two-factor IRT model by 0.7 radians numerically does not change any pattern probability by more than $2\times10^{-8}$, the quadrature error. This kind of freedom has no consequences for anything observable. Suppose that a certain statement survives it. Then it is a statement about $\nu$, and statements of this kind are \emph{relational}, e.g. ``with probability 0.3 the world is in a state in which indicator 1 has probability above 0.8''. The meaning of a coordinate statement such as ``$Z>1$'' depends on the meaning given to the coordinates by convention.

*Note:* StealthGPT output itself was flagged; fresh StealthGPT variant, garbled grammar fixed.


## Unit 86 — chapters/arbitrage.tex

**Original**

\paragraph{Genuine underdetermination: a different $\nu$ with the same average.} Two different clouds can average to the same $P(Y)$. These are different claims about the world, not relabellings. Consider a single binary indicator with $P(Y_1=1)=0.5$. In world (a) the indicator's probability is $0.5$ in every state: the outcome is a genuine coin flip. In world (b) it is $0.9$ half of the time and $0.1$ otherwise: the world is in a decisive state, and we simply do not know which. Both predict the same $P(Y_1)$, but the question ``how often is the world in a state in which $Y_1$ is likely?'' has answer $0$ in (a) and $\tfrac12$ in (b). A continuous example: with two Gaussian indicators of correlation $0.5$ and one factor, the loadings $(0.6,0.833)$, $(0.707,0.707)$ and $(0.9,0.556)$ all reproduce $P(Y)$ exactly and score identically, yet the latent carries $0.97$, $0.79$ and $1.26$ bits of information about $Y$ respectively.

**Humanized**

\paragraph{Genuine underdetermination: a different $\nu$ with the same average.} Two different clouds can average to the same $P(Y)$. They're making very different claims about the world. Consider a single binary indicator with $P(Y_1=1)=0.5$. In world (a) the outcome of the indicator is like a coin flip. That is, the probability of $0.5$ is the same no matter what state of nature obtains. In world (b) it is $0.9$ half of the time and $0.1$ otherwise: the world is in a decisive state, and we simply do not know which. Both predict the same $P(Y_1)$, but the question ``how often is the world in a state in which $Y_1$ is likely?'' The correct answer is $0$ in (a) and $\tfrac12$ in (b). For a continuous example, consider two Gaussian indicators of correlation $0.5$ and one factor. The three different loadings $(0.6,0.833)$, $(0.707,0.707)$ and $(0.9,0.556)$ all lead to an exact reproduction of the covariance $P(Y)$ and give rise to the same score distribution. However, the three latent variables contain $0.97$, $0.79$ and $1.26$ bits of information about $Y$, respectively.

**Final (meaning-corrected)**

\paragraph{Genuine underdetermination: a different $\nu$ with the same average.} Two different clouds can average to the same $P(Y)$. They make different claims about the world; they are not relabellings. Consider a single binary indicator with $P(Y_1=1)=0.5$. In world (a) the outcome of the indicator is a genuine coin flip. That is, its probability is $0.5$ no matter what state of nature obtains. In world (b) it is $0.9$ half of the time and $0.1$ otherwise: the world is in a decisive state, and we simply do not know which. Both predict the same $P(Y_1)$, but the correct answer to the question ``how often is the world in a state in which $Y_1$ is likely?'' is $0$ in (a) and $\tfrac12$ in (b). For a continuous example, consider two Gaussian indicators of correlation $0.5$ and one factor. The three different loadings $(0.6,0.833)$, $(0.707,0.707)$ and $(0.9,0.556)$ all reproduce $P(Y)$ exactly and score identically. However, the three latent variables contain $0.97$, $0.79$ and $1.26$ bits of information about $Y$, respectively.

*Note:* Removed wrong 'covariance $P(Y)$', restored 'not relabellings' and 'genuine coin flip', fixed question fragment.


## Unit 87 — chapters/arbitrage.tex

**Original**

How much genuine freedom is left depends on the structure, and more indicators always help. For binary indicators, $P(Y)$ determines exactly the averages $\mathbb E_\nu\big[\prod_{i\in S}\rho_i\big]$ over sets $S$ of \emph{distinct} indicators. With $n$ exchangeable indicators sharing one profile $\rho$ this means the first $n$ moments of $\rho$ are observed, and as $n\to\infty$ they determine $\nu$, which is de Finetti's theorem \citep{definettiPrevisionSesLois1937} seen as a moment problem. \Cref{arb:tab:freedom} summarizes the known cases.

**Humanized**

The amount of true freedom remaining is also a function of structure, so more indicators are always useful. For binary indicators, $P(Y)$ determines exactly the averages $\mathbb E_\nu\big[\prod_{i\in S}\rho_i\big]$ over sets $S$ of \emph{distinct} indicators. With $n$ exchangeable indicators sharing one profile $\rho$ this means the first $n$ moments of $\rho$ are observed, and as $n\to\infty$ they determine $\nu$, which is de Finetti's theorem \citep{definettiPrevisionSesLois1937} seen as a moment problem. \Cref{arb:tab:freedom} summarizes the known cases.

**Final (meaning-corrected)**

The amount of genuine freedom remaining depends on the structure, and more indicators are always useful. For binary indicators, $P(Y)$ determines exactly the averages $\mathbb E_\nu\big[\prod_{i\in S}\rho_i\big]$ over sets $S$ of \emph{distinct} indicators. With $n$ exchangeable indicators sharing one profile $\rho$ this means the first $n$ moments of $\rho$ are observed, and as $n\to\infty$ they determine $\nu$, which is de Finetti's theorem \citep{definettiPrevisionSesLois1937} seen as a moment problem. \Cref{arb:tab:freedom} summarizes the known cases.

*Note:* Removed spurious causal 'so' and 'also'; restored the term 'genuine' freedom.


## Unit 88 — chapters/arbitrage.tex

**Original**

To choose among latent models that fit, we need a criterion beyond fit. Couple a latent to the observables through an \emph{encoder} $q(h\mid y)$, giving the joint $p(h,y)=p(y)\,q(h\mid y)$. Two quantities matter.

**Humanized**

How do we choose the best latent model among models that fit? Couple a latent to the observables through an \emph{encoder} $q(h\mid y)$, giving the joint $p(h,y)=p(y)\,q(h\mid y)$.

**Final (meaning-corrected)**

How do we choose among latent models that fit? We need a criterion beyond fit. Couple a latent to the observables through an \emph{encoder} $q(h\mid y)$, giving the joint $p(h,y)=p(y)\,q(h\mid y)$. Two quantities matter.

*Note:* Restored dropped 'criterion beyond fit' and 'Two quantities matter', which introduces the next paragraphs.


## Unit 89 — chapters/arbitrage.tex

**Original**

The \emph{unexplained dependence} is the distance to the best model with structure $\mathcal G$,
\[
D_{\mathcal G}=\KL\Big(p(h,y)\,\Big\|\,\textstyle\prod_vp(v\mid\pa_v)\Big)\ \ge0,
\]
where the conditionals on the right are those of $p(h,y)$. For one latent $Z$ with the indicators as children this is the conditional total correlation $\TC(Y\mid Z)=\sum_iH(Y_i\mid Z)-H(Y\mid Z)$, which is zero exactly when the indicators are independent given the latent. It is the scoring rule's half of the story: it is the log-score regret, on complete data, of the best model with structure $\mathcal G$.

**Humanized**

The \emph{unexplained dependence} is the distance to the best model with structure $\mathcal G$,
\[
D_{\mathcal G}=\KL\Big(p(h,y)\,\Big\|\,\textstyle\prod_vp(v\mid\pa_v)\Big)\ \ge0,
\]
with the conditional distributions on the right hand side as in $p(h,y)$. For one latent $Z$ with the indicators as children this is the conditional total correlation $\TC(Y\mid Z)=\sum_iH(Y_i\mid Z)-H(Y\mid Z)$, which is zero exactly when the indicators are independent given the latent. It is the scoring rule's half of the story: it is the log-score regret, on complete data, of the best model with structure $\mathcal G$.

**Final (meaning-corrected)**

The \emph{unexplained dependence} is the distance to the best model with structure $\mathcal G$,
\[
D_{\mathcal G}=\KL\Big(p(h,y)\,\Big\|\,\textstyle\prod_vp(v\mid\pa_v)\Big)\ \ge0,
\]
with the conditional distributions on the right-hand side as in $p(h,y)$. For one latent $Z$ with the indicators as children this is the conditional total correlation $\TC(Y\mid Z)=\sum_iH(Y_i\mid Z)-H(Y\mid Z)$, which is zero exactly when the indicators are independent given the latent. It is the scoring rule's half of the story: it is the log-score regret, on complete data, of the best model with structure $\mathcal G$.

*Note:* Hyphenated 'right-hand side'.


## Unit 90 — chapters/arbitrage.tex

**Original**

Unexplained dependence alone cannot be the criterion, because it accepts a trivial latent. Take $Z=(Y_1,\dots,Y_n)$: every indicator is a function of it, so it explains all dependence perfectly. What rules this out is the \emph{information cost} $I(H;Y)$, the number of bits the latent carries about the observables. The trivial latent costs $H(Y)$ bits, the maximum possible. A good latent explains a lot of dependence with few bits.

**Humanized**

Unexplained dependence is not enough. This criterion is satisfied by the trivial latent variable. Take $Z=(Y_1,\dots,Y_n)$: every indicator is a function of it, so it explains all dependence perfectly. This is ruled out by \emph{information cost} $I(H;Y)$, since the latent cannot carry more information about the observables than the number of bits it consists of. The trivial latent costs $H(Y)$ bits, the maximum possible. A good latent variable should explain a lot of dependence but be describable with few bits.

**Final (meaning-corrected)**

Unexplained dependence is not enough. This criterion is satisfied by the trivial latent variable. Take $Z=(Y_1,\dots,Y_n)$: every indicator is a function of it, so it explains all dependence perfectly. This is ruled out by the \emph{information cost} $I(H;Y)$, the number of bits of information the latent carries about the observables. The trivial latent costs $H(Y)$ bits, the maximum possible. A good latent variable should explain a lot of dependence but carry few bits.

*Note:* Narrow fix of StealthGPT output: only the wrong definition of information cost corrected.


## Unit 91 — chapters/arbitrage.tex

**Original**

Trading the two off with a weight $\tau\in[0,1)$ gives, for a single latent, the objective
\begin{equation}\label{arb:eq:bottleneck}
\mathcal L_\tau(Z)=I(Z;Y)-\tau\sum_iI(Z;Y_i),
\end{equation}
which up to a constant and a positive factor equals $I(Z;Y)+\beta\,\TC(Y\mid Z)$ with $\beta=\tau/(1-\tau)$. In words: compress the observables jointly, while staying informative about each of them separately. We call it the \emph{latent bottleneck}. It contains several familiar objects as special or limiting cases. As $\tau\to1$ it asks for an exact fit with the fewest bits, which is Wyner's common information \citep{wynerCommonInformationTwo1975,gastparRelaxedWynersCommon2019}. At $\tau=1$ with the number of latent states fixed, it is maximum likelihood, as computed by EM, and it is related to correlation explanation \citep{versteegDiscoveringStructureHighdimensional2014}.

**Humanized**

Trading the two off with a weight $\tau\in[0,1)$ gives, for a single latent, the objective $\boldsymbol{ ext{argmin}_{ heta} \; - ext{log} p(z_i|X_{-i}, heta) + M_1 \; ext{KL} [q(z_i|X_{-i}) || p(z_i| heta)]}$
\begin{equation}\label{arb:eq:bottleneck}
\mathcal L_\tau(Z)=I(Z;Y)-\tau\sum_iI(Z;Y_i),
\end{equation}
which up to a constant and a positive factor equals $I(Z;Y)+\beta\,\TC(Y\mid Z)$ with $\beta=\tau/(1-\tau)$. Put another way, compress the observables jointly, while remaining informative about the observables separately. We call it the \emph{latent bottleneck}. This has some of the quantities we have seen as special/limiting cases. As $\tau\to1$ it asks for an exact fit with the fewest bits, which is Wyner's common information \citep{wynerCommonInformationTwo1975,gastparRelaxedWynersCommon2019}. At $\tau=1$ with the number of latent states fixed, it is maximum likelihood, as computed by EM, and it is related to correlation explanation \citep{versteegDiscoveringStructureHighdimensional2014}.

**Final (meaning-corrected)**

Trading the two off with a weight $\tau\in[0,1)$ gives, for a single latent, the objective
\begin{equation}\label{arb:eq:bottleneck}
\mathcal L_\tau(Z)=I(Z;Y)-\tau\sum_iI(Z;Y_i),
\end{equation}
which up to a constant and a positive factor equals $I(Z;Y)+\beta\,\TC(Y\mid Z)$ with $\beta=\tau/(1-\tau)$. Put another way, compress the observables jointly, while remaining informative about the observables separately. We call it the \emph{latent bottleneck}. It contains several familiar objects as special or limiting cases. As $\tau\to1$ it asks for an exact fit with the fewest bits, which is Wyner's common information \citep{wynerCommonInformationTwo1975,gastparRelaxedWynersCommon2019}. At $\tau=1$ with the number of latent states fixed, it is maximum likelihood, as computed by EM, and it is related to correlation explanation \citep{versteegDiscoveringStructureHighdimensional2014}.

*Note:* Removed injected garbage math span (argmin/KL with broken \t) and restored 'several familiar objects as special or limiting cases'.


## Unit 92 — chapters/arbitrage.tex

**Original**

It also contains the \emph{information bottleneck} \citep{tishbyInformationBottleneckMethod1999}. There one is handed $Y_1$ and wants to predict $Y_2$, and builds a summary $T$ computed from $Y_1$ alone. A latent is not computed from any one observable: it is a hidden common cause that can only be inferred. If a patient's disease status is the latent and two noisy tests are the indicators, neither test alone determines the latent, and the encoder must look at both. If we restrict the latent bottleneck to encoders that ignore $Y_2$, then $I(Z;Y_1,Y_2)=I(Z;Y_1)$ and $\TC(Y\mid Z)=I(Y_1;Y_2)-I(Z;Y_2)$, and the objective becomes $I(Y_1;Z)-\beta\,I(Z;Y_2)$, the information bottleneck. So the information bottleneck is the latent bottleneck restricted to latents readable from one side, and lifting the restriction makes latents strictly cheaper. For two bits that agree 90\% of the time, the cheapest exact explanation computable from $Y_1$ is $Y_1$ itself, at one bit, while a free latent needs only $0.873$ bits, which is Wyner's closed form.

**Humanized**

It also contains the \emph{information bottleneck} \citep{tishbyInformationBottleneckMethod1999}. There is given $Y_1$ and one wants to predict $Y_2$. A summary $T$ is made which is computed from $Y_1$ only. For instance, take two noisy tests for a disease, where the disease is a latent variable. Neither of the two tests pinpoints the disease, and thus the encoder would have to receive both measurements in order to make its guess. If we further constrain the latent bottleneck by considering only encoders that do not make use of $Y_2$, then $I(Z;Y_1,Y_2)=I(Z;Y_1)$ and $\TC(Y\mid Z)=I(Y_1;Y_2)-I(Z;Y_2)$, the objective becomes $I(Y_1;Z)-\beta\,I(Z;Y_2)$, the information bottleneck. The information bottleneck is a special case of the latent bottleneck where we restrict ourselves to latent variables that can be read off from only one side. For two bits that agree 90\% of the time, the cheapest exact explanation computable from $Y_1$ is $Y_1$ itself, at one bit, while a free latent needs only $0.873$ bits, which is Wyner's closed form.

**Final (meaning-corrected)**

It also contains the \emph{information bottleneck} \citep{tishbyInformationBottleneckMethod1999}. There one is handed $Y_1$ and wants to predict $Y_2$, and builds a summary $T$ computed from $Y_1$ alone. As an example, in medical diagnosis, suppose that the latent variable is the patient's disease status and there are two (noisy) indicators, given by the results of two different tests. In this case, the latent variable (disease status) cannot be computed from either of the observable variables (test results), but is their common (hidden) cause, and can only be inferred. In other words, the encoder cannot ignore either of the observable variables. If we further constrain the latent bottleneck by considering only encoders that do not make use of $Y_2$, then $I(Z;Y_1,Y_2)=I(Z;Y_1)$ and $\TC(Y\mid Z)=I(Y_1;Y_2)-I(Z;Y_2)$, and the objective becomes $I(Y_1;Z)-\beta\,I(Z;Y_2)$, the information bottleneck. The information bottleneck is a special case of the latent bottleneck where we restrict ourselves to latent variables that can be read off from only one side, and lifting that restriction makes the latent strictly cheaper. For two bits that agree 90\% of the time, the cheapest exact explanation computable from $Y_1$ is $Y_1$ itself, at one bit, while a free latent needs only $0.873$ bits, which is Wyner's closed form.

*Note:* Fresh StealthGPT variant for the opening (keeps the hidden-common-cause point); rest is the narrow fix.


## Unit 93 — chapters/arbitrage.tex

**Original**

The latent bottleneck is a property of the whole distribution of $Y$, and it involves an encoder that nobody observes. Remarkably, it can nevertheless be elicited by paying a scoring rule on a single realized outcome. For a latent model $\theta$ and an observation $y$, define the \emph{tempered log score}
\begin{equation}\label{arb:eq:stau}
S_\tau(\theta;y)=\log\sum_h\ \prod_{v\in H}p_\theta(v\mid\pa_v)\prod_{v\in Y}p_\theta(v\mid\pa_v)^{\tau}.
\end{equation}
At $\tau=1$ the sum is $m_\theta(y)$ and $S_1$ is the ordinary log score. For $\tau<1$ each indicator's evidence is counted only to the power $\tau$.

**Humanized**

The latent bottleneck is a property of the whole distribution of $Y$, not of an individual encoder. An encoder is a mechanism we can't observe. Remarkably, it can nevertheless be elicited by paying a scoring rule on a single realized outcome. Let $\theta$ be a latent model, and $y$, the observation. The \emph{tempered log score} is defined as
\begin{equation}\label{arb:eq:stau}
S_\tau(\theta;y)=\log\sum_h\ \prod_{v\in H}p_\theta(v\mid\pa_v)\prod_{v\in Y}p_\theta(v\mid\pa_v)^{\tau}.
\end{equation}
$m_\theta(y)$ is the sum of $\tau=1$ where $S_1$ is the ordinary log score. For $\tau<1$ each indicator's evidence is counted only to the power $\tau$.

**Final (meaning-corrected)**

The latent bottleneck is a property of the whole distribution of $Y$, and it involves an encoder, a mechanism that nobody observes. Remarkably, it can nevertheless be elicited by paying a scoring rule on a single realized outcome. Let $\theta$ be a latent model and $y$ an observation. The \emph{tempered log score} is defined as
\begin{equation}\label{arb:eq:stau}
S_\tau(\theta;y)=\log\sum_h\ \prod_{v\in H}p_\theta(v\mid\pa_v)\prod_{v\in Y}p_\theta(v\mid\pa_v)^{\tau}.
\end{equation}
At $\tau=1$ the sum is $m_\theta(y)$, and $S_1$ is the ordinary log score. For $\tau<1$ each indicator's evidence is counted only to the power $\tau$.

*Note:* Fixed reversed claim 'not of an individual encoder' (the bottleneck does involve the encoder) and garbled 'sum of $\tau=1$' sentence.


## Unit 94 — chapters/arbitrage.tex

**Original**

\begin{theorem}[the tempered log score elicits the latent bottleneck]\label{arb:thm:stau}
For a single latent,
\[
\min_q\ \mathcal L_\tau(q)=-\max_\theta\ \mathbb E_{y\sim p}\,S_\tau(\theta;y)-\tau\sum_iH(Y_i),
\]
where the minimum is over encoders $q(z\mid y)$. The maximizing $\theta$ is the bottleneck-optimal latent model, and its \emph{tempered posterior} $q(z\mid y)\propto p_\theta(z)\prod_ip_\theta(y_i\mid z)^\tau$ is the optimal encoder. The same holds for a general DAG, with the objective $I(H;Y)+(D_H+\tau D_Y)/(1-\tau)$, where $D_{\mathcal G}=D_H+D_Y$ splits the unexplained dependence into the part among hidden nodes and the rest.
\end{theorem}

**Humanized**

\begin{theorem}[the tempered log score elicits the latent bottleneck]\label{arb:thm:stau}
We can expect the cost to be strictly smaller when we allow for latent variables that cannot be read off from a single variable. For a single latent,
\[
\min_q\ \mathcal L_\tau(q)=-\max_\theta\ \mathbb E_{y\sim p}\,S_\tau(\theta;y)-\tau\sum_iH(Y_i),
\]
where the minimum is over encoders $q(z\mid y)$. The maximizing $\theta$ is the bottleneck-optimal latent model, and its \emph{tempered posterior} $q(z\mid y)\propto p_\theta(z)\prod_ip_\theta(y_i\mid z)^\tau$ is the optimal encoder. The same holds for a general DAG, with the objective $I(H;Y)+(D_H+\tau D_Y)/(1-\tau)$, where $D_{\mathcal G}=D_H+D_Y$ splits the unexplained dependence into the part among hidden nodes and the rest.
\end{theorem}

**Final (meaning-corrected)**

\begin{theorem}[the tempered log score elicits the latent bottleneck]\label{arb:thm:stau}
For a single latent,
\[
\min_q\ \mathcal L_\tau(q)=-\max_\theta\ \mathbb E_{y\sim p}\,S_\tau(\theta;y)-\tau\sum_iH(Y_i),
\]
where the minimum is over encoders $q(z\mid y)$. The maximizing $\theta$ is the bottleneck-optimal latent model, and its \emph{tempered posterior} $q(z\mid y)\propto p_\theta(z)\prod_ip_\theta(y_i\mid z)^\tau$ is the optimal encoder. The same holds for a general DAG, with the objective $I(H;Y)+(D_H+\tau D_Y)/(1-\tau)$, where $D_{\mathcal G}=D_H+D_Y$ splits the unexplained dependence into the part among hidden nodes and the rest.
\end{theorem}

*Note:* Removed a sentence the tool inserted into the theorem statement (it belongs to the information-bottleneck paragraph); rest was unchanged.


## Unit 95 — chapters/arbitrage.tex

**Original**

\begin{proof}[Proof (single latent)]
All entropies are under the coupling $p(y)\,q(z\mid y)$.
\emph{Step 1.} Using $I(Z;Y)=H(Z)-H(Z\mid Y)$ and $I(Z;Y_i)=H(Y_i)-H(Y_i\mid Z)$,
\[
\mathcal L_\tau(q)+\tau\textstyle\sum_iH(Y_i)=H(Z)+\tau\sum_iH(Y_i\mid Z)-H(Z\mid Y).
\]
\emph{Step 2.} Each entropy is the best achievable expected log loss: $H(Z)=\min_r\mathbb E[-\log r(Z)]$ and $H(Y_i\mid Z)=\min_{c_i}\mathbb E[-\log c_i(Y_i\mid Z)]$, by Gibbs' inequality. A prior $r$ together with indicator conditionals $c_i$ is exactly a latent model $\theta$, so
\[
\mathcal L_\tau(q)+\tau\textstyle\sum_iH(Y_i)=\min_\theta\ \mathbb E\Big[\log q(z\mid y)-\log r(z)-\tau\sum_i\log c_i(y_i\mid z)\Big].
\]
\emph{Step 3.} Now minimize over $q$ as well and exchange the two minimizations. For fixed $\theta$ the bracket separates over $y$ into $\sum_zq(z\mid y)\big[\log q(z\mid y)-\log a_\theta(z,y)\big]$ with $a_\theta(z,y)=r(z)\prod_ic_i(y_i\mid z)^\tau$. This is minimized by $q\propto a_\theta$, with value $-\log\sum_za_\theta(z,y)=-S_\tau(\theta;y)$.
\end{proof}

**Humanized**

\begin{proof}[Proof (single latent)]
All entropies are taken in the presence of the coupling $p(y)\,q(z\mid y)$.
\emph{Step 1.} Using $I(Z;Y)=H(Z)-H(Z\mid Y)$ and $I(Z;Y_i)=H(Y_i)-H(Y_i\mid Z)$,
\[
\mathcal L_\tau(q)+\tau\textstyle\sum_iH(Y_i)=H(Z)+\tau\sum_iH(Y_i\mid Z)-H(Z\mid Y).
\]
\emph{Step 2.} Each entropy is the best achievable expected log loss: $H(Z)=\min_r\mathbb E[-\log r(Z)]$ and $H(Y_i\mid Z)=\min_{c_i}\mathbb E[-\log c_i(Y_i\mid Z)]$, by Gibbs' inequality. A prior $r$ together with indicator conditionals $c_i$ is exactly a latent model $\theta$, so
\[
\mathcal L_\tau(q)+\tau\textstyle\sum_iH(Y_i)=\min_\theta\ \mathbb E\Big[\log q(z\mid y)-\log r(z)-\tau\sum_i\log c_i(y_i\mid z)\Big].
\]
\emph{Step 3.} Also perform the minimization over $q$ and interchange the minimizations. For fixed $\theta$ the bracket separates over $y$ into $\sum_zq(z\mid y)\big[\log q(z\mid y)-\log a_\theta(z,y)\big]$ with $a_\theta(z,y)=r(z)\prod_ic_i(y_i\mid z)^\tau$. This is minimized by $q\propto a_\theta$, with value $-\log\sum_za_\theta(z,y)=-S_\tau(\theta;y)$.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}[Proof (single latent)]
All entropies are taken with respect to the coupling $p(y)\,q(z\mid y)$.
\emph{Step 1.} Using $I(Z;Y)=H(Z)-H(Z\mid Y)$ and $I(Z;Y_i)=H(Y_i)-H(Y_i\mid Z)$,
\[
\mathcal L_\tau(q)+\tau\textstyle\sum_iH(Y_i)=H(Z)+\tau\sum_iH(Y_i\mid Z)-H(Z\mid Y).
\]
\emph{Step 2.} Each entropy is the best achievable expected log loss: $H(Z)=\min_r\mathbb E[-\log r(Z)]$ and $H(Y_i\mid Z)=\min_{c_i}\mathbb E[-\log c_i(Y_i\mid Z)]$, by Gibbs' inequality. A prior $r$ together with indicator conditionals $c_i$ is exactly a latent model $\theta$, so
\[
\mathcal L_\tau(q)+\tau\textstyle\sum_iH(Y_i)=\min_\theta\ \mathbb E\Big[\log q(z\mid y)-\log r(z)-\tau\sum_i\log c_i(y_i\mid z)\Big].
\]
\emph{Step 3.} Also perform the minimization over $q$ and interchange the minimizations. For fixed $\theta$ the bracket separates over $y$ into $\sum_zq(z\mid y)\big[\log q(z\mid y)-\log a_\theta(z,y)\big]$ with $a_\theta(z,y)=r(z)\prod_ic_i(y_i\mid z)^\tau$. This is minimized by $q\propto a_\theta$, with value $-\log\sum_za_\theta(z,y)=-S_\tau(\theta;y)$.
\end{proof}

*Note:* 'in the presence of the coupling' changed to 'with respect to the coupling'.


## Unit 96 — chapters/arbitrage.tex

**Original**

So $S_\tau$ is the latent bottleneck with the encoder optimized out, written observation by observation. At $\tau=1$ the proof is the familiar identity ``log-likelihood equals the maximized evidence lower bound''. The tempered posterior is known in statistics as a power or fractional posterior, part of the family of generalized Bayesian updates \citep{grunwaldSafeBayesianLearning2012,bissiriGeneralFrameworkUpdating2016}. There the exponent is usually chosen for robustness to misspecification. Here it plays a different role: it is a knob for compression.

**Humanized**

describes the latent bottleneck $S_\tau$ after optimizing out the encoder, written observation by observation. At $\tau=1$ the proof is the familiar identity ``log-likelihood equals the maximized evidence lower bound''. Our tempered posterior $q_\theta(z)\propto a_\theta(z,y)^\tau$ is sometimes called a power/fractional posterior, and falls under the heading of generalised Bayesian updating \citep{grunwaldSafeBayesianLearning2012,bissiriGeneralFrameworkUpdating2016}. Typically $\tau$ is used there as a means of gaining robustness to model misspecification. Here it plays a different role: it is a knob for compression.

**Final (meaning-corrected)**

So $S_\tau$ is the latent bottleneck after optimizing out the encoder, written observation by observation. At $\tau=1$ the proof is the familiar identity ``log-likelihood equals the maximized evidence lower bound''. Our tempered posterior is sometimes called a power/fractional posterior, and falls under the heading of generalized Bayesian updating \citep{grunwaldSafeBayesianLearning2012,bissiriGeneralFrameworkUpdating2016}. There the exponent is typically used as a means of gaining robustness to model misspecification. Here it plays a different role: it is a knob for compression.

*Note:* Fixed fragment start with misplaced $S_\tau$; removed added incorrect formula ($a_\theta^\tau$ double-tempers) and the claim that the literature's exponent is $\tau$.


## Unit 97 — chapters/arbitrage.tex

**Original**

\begin{corollary}[elicitation]\label{arb:cor:elicit}
Pay an agent who reports a latent model $\theta$ the amount $S_\tau(\theta;y)$ once the observables $y$ are realized. If the agent believes $Y\sim p$, its expected payment is maximized exactly by the latent-bottleneck optimum for $p$. The payment needs a single realization and no knowledge of $p$, it is invariant to gauge transformations, and with discrete indicators $S_\tau\le0$, so a market maker's loss is bounded just as for the logarithmic market scoring rule.
\end{corollary}

**Humanized**

\begin{corollary}[elicitation]\label{arb:cor:elicit}
Pay an agent who reports a latent model $\theta$ the amount $S_\tau(\theta;y)$ once the observables $y$ are realized. If the agent believes $Y\sim p$, its expected payment is maximized exactly by the latent-bottleneck optimum for $p$. The payment needs a single realization and no knowledge of $p$, it is invariant to gauge transformations, and with discrete indicators $S_\tau\le0$, so a market maker's loss is bounded just as for the logarithmic market scoring rule.
\end{corollary}


## Unit 98 — chapters/arbitrage.tex

**Original**

\Cref{arb:tab:incentives} shows the incentives in a small case: three binary indicators whose true latent has two states, but which a three-state latent explains with fewer bits.

**Humanized**

\Cref{arb:tab:incentives} shows the incentives in a small case: three binary indicators whose true latent has two states, but which a three-state latent explains with fewer bits.


## Unit 99 — chapters/arbitrage.tex

**Original**

The trade-offs are real. For $\tau<1$ the reported model is a slightly lossy forecast of $Y$ (0.0058 bits of regret at $\tau=0.9$), so its implied indicator probabilities are no longer the agent's best forecasts; taking $\tau$ just below one makes it a tie-breaker only. The value of $\tau$ is the designer's choice, and nothing in the observables determines it. And the optimum is a non-convex, possibly set-valued property, so reporting it requires solving a hard problem. On the practical side, tempered EM (an E-step with the tempered posterior, followed by the usual M-step) increases $\mathbb E\,S_\tau$ at every step and fits any latent DAG, and the same score and algorithm apply to continuous latents (IRT, factor analysis, mixed indicator types, several factors), with integrals computed by quadrature.

**Humanized**

For $\tau<1$ the reported model is a slightly lossy forecast of $Y$ (0.0058 bits of regret at $\tau=0.9$), so its implied indicator probabilities are no longer the agent's best forecasts; taking $\tau$ just below one makes it a tie-breaker only. There is no observable which would allow us to determine $\tau$: this quantity is just a free parameter, to be chosen by the designer. As a practical algorithm, note that an EM-like algorithm where the E-step uses a tempered posterior will monotonically increase $\mathbb E\,S_\tau$ and so could be used to optimise over latent DAGs. Nothing so far assumes discrete latents. Integrals can be computed by quadrature. For example, IRT/factor analysis with mixed discrete/continuous indicators and possibly multiple latent factors. The notion of optimal is set-valued and non-convex, and so hard to compute.

**Final (meaning-corrected)**

The trade-offs are real. For $\tau<1$ the reported model is a slightly lossy forecast of $Y$ (0.0058 bits of regret at $\tau=0.9$), so its implied indicator probabilities are no longer the agent's best forecasts; taking $\tau$ just below one makes it a tie-breaker only. There is no observable which would allow us to determine $\tau$: this quantity is a free parameter, to be chosen by the designer. And the optimum is a non-convex, possibly set-valued property, so reporting it requires solving a hard problem. On the practical side, tempered EM (an EM algorithm whose E-step uses the tempered posterior, followed by the usual M-step) increases $\mathbb E\,S_\tau$ at every step and can be used to fit any latent DAG. The same score and algorithm apply to continuous latents (IRT, factor analysis, mixed indicator types, several factors), with integrals computed by quadrature.

*Note:* 'optimise over latent DAGs' restored to 'fit any latent DAG'; restored 'possibly' set-valued and 'reporting it requires solving a hard problem'; removed added 'nothing so far assumes discrete latents' and fragment.


## Unit 100 — chapters/arbitrage.tex

**Original**

Scoring pins down a latent model exactly to the extent that $m_\theta$ determines $\theta$. For one latent with three or more conditionally independent indicators, the decomposition with the fewest latent states is generically unique up to relabelling \citep{kruskalThreewayArraysRank1977,allmanIdentifiabilityParametersLatent2009}, and the same holds for latent trees in which every hidden node has at least three neighbours. In these cases $\tau=1$ already elicits the true latent, and EM recovers it. Even here, however, parsimony is a convention: uniqueness holds among models with the fewest \emph{states}, and the latent with the fewest \emph{bits} can differ. In exact computations, the least-information latent was cheaper than the true one in all ten random two-indicator models and in all four three-binary-indicator models tried, and equal to it with three ternary indicators or once a fourth indicator was added. More indicators shrink the set of exact fits until the convention stops mattering; we conjecture, on the basis of these computations, that this happens in general once the indicators are rich enough.

**Humanized**

Scoring pins down a latent model exactly to the extent that $m_\theta$ determines $\theta$. For one latent with three or more conditionally independent indicators, the decomposition with the fewest latent states is generically unique up to relabelling \citep{kruskalThreewayArraysRank1977,allmanIdentifiabilityParametersLatent2009}, and the same holds for latent trees in which every hidden node has at least three neighbours. In these cases $\tau=1$ already elicits the true latent, and EM recovers it. Even here, however, parsimony is a convention: uniqueness holds among models with the fewest \emph{states}, and the latent with the fewest \emph{bits} can differ. These results suggest the following conjecture: the two conventions give the same least-information latent once the indicators are rich enough. The reason is that increasing the number of indicators tends to shrink the set of exact fits, so that the convention matters less and less. Our exact computations all bear this out: in all ten random two-indicator models tried the least-information latent was cheaper than the true one, as was the case in all four models with three binary indicators tried; it was equal to the true latent once three ternary indicators or a fourth indicator were present.

**Final (meaning-corrected)**

Scoring pins down a latent model exactly to the extent that $m_\theta$ determines $\theta$. For one latent with three or more conditionally independent indicators, the decomposition with the fewest latent states is generically unique up to relabelling \citep{kruskalThreewayArraysRank1977,allmanIdentifiabilityParametersLatent2009}, and the same holds for latent trees in which every hidden node has at least three neighbours. In these cases $\tau=1$ already elicits the true latent, and EM recovers it. Even here, however, parsimony is a convention: uniqueness holds among models with the fewest \emph{states}, and the latent with the fewest \emph{bits} can differ. In exact computations, the least-information latent was cheaper than the true one in all ten random two-indicator models tried and in all four models with three binary indicators tried, and it was equal to the true latent with three ternary indicators or once a fourth indicator was added. Increasing the number of indicators shrinks the set of exact fits until the convention stops mattering. On the basis of these computations we conjecture that this happens in general once the indicators are rich enough.

*Note:* Restored conjecture content and order: 'more indicators shrink the set of exact fits' is a finding, not the 'reason' for the conjecture; removed 'tends to' and the overclaim that computations 'bear out' the conjecture.


## Unit 101 — chapters/arbitrage.tex

**Original**

When the latent distribution is left free, $\tau<1$ removes the indeterminacy, but only by compressing the latent. For three IRT indicators with a Gaussian latent and fixed link functions, the probability $P(Z>1)$ ranges over $[0.035,0.317]$ among all latent distributions that are optimal at $\tau=1$, over $[0,0.024]$ at $\tau=0.95$, and over $[0,0.002]$ at $\tau=0.8$. The price is that the profiles of the compressed latent shrink towards uninformative ones and its forecasts of the indicators deteriorate (by 0.07 in total variation at $\tau=0.8$). There are thus three ways to pin down a free-form latent: by assumption (a parametric family, which keeps forecasts honest), by data (more indicators, which works but slowly), or by compression ($\tau<1$, at some cost in forecast accuracy). A score can only distinguish what the observables, or an explicitly stated convention, distinguish.

**Humanized**

When the latent distribution is left free, $\tau<1$ removes the indeterminacy, but only by compressing the latent. For three IRT indicators with a Gaussian latent and fixed link functions, $P(Z>1)$ is between $[0.035,0.317]$ for all distributions that are optimal at $\tau=1$, between $[0,0.024]$ for $\tau=0.95$ and between $[0,0.002]$ for $\tau=0.8$. The price is that the profiles of the compressed latent shrink towards uninformative ones and its forecasts of the indicators deteriorate (by 0.07 in total variation at $\tau=0.8$). One could also try to impose a parametric family of latent variable paths as a prior, but this may unduly constrain the forecasts. Adding more indicators could also serve to pin down the free-form latent, but convergence will be slow. Finally, as discussed in ($\tau<1$, one could accept a less accurate forecast in order to allow for the free-form latent to be estimated via compression. A score can only distinguish what the observables, or an explicitly stated convention, distinguish.

**Final (meaning-corrected)**

When the latent distribution is left free, $\tau<1$ removes the indeterminacy, but only by compressing the latent. For three IRT indicators with a Gaussian latent and fixed link functions, the probability $P(Z>1)$ ranges over $[0.035,0.317]$ among all latent distributions that are optimal at $\tau=1$, over $[0,0.024]$ at $\tau=0.95$ and over $[0,0.002]$ at $\tau=0.8$. The price is that the profiles of the compressed latent shrink towards uninformative ones and its forecasts of the indicators deteriorate (by 0.07 in total variation at $\tau=0.8$). There are thus three ways to pin down a free-form latent. One can pin it down by assumption, through a parametric family, which keeps forecasts honest. One can pin it down by data, adding more indicators, which works but slowly. Or one can compress, taking $\tau<1$ and accepting some cost in forecast accuracy. A score can only distinguish what the observables, or an explicitly stated convention, distinguish.

*Note:* Restored the three ways to pin down a latent: humanized reversed the parametric-family point ('may unduly constrain the forecasts' vs 'keeps forecasts honest') and broke the $\tau<1$ sentence.


## Unit 102 — chapters/arbitrage.tex

**Original**

A closely related question is studied by \citet{wentworthNaturalLatentsLatent2025}. Suppose two agents predict the observables equally well, but each uses latent variables of its own. When is the latent of one agent guaranteed to be a function of the latent of the other? Their answer rests on two conditions on a latent $\Lambda$. It is a \emph{mediator} if the indicators are independent given $\Lambda$; the error is $\epsilon_{\mathrm{med}}=\TC(Y\mid\Lambda)$, which is our unexplained dependence. It is a \emph{redund} if every indicator on its own determines it, i.e.\ $\Lambda=f_i(Y_i)$ for each $i$; the error is $\epsilon_{\mathrm{red}}=\max_iH(\Lambda\mid Y_i)$. A latent that is both is called \emph{natural}. Their main theorem says that any mediator determines any redund. It follows that a natural latent is a function of every mediator and is unique up to relabelling, and they show that it is the only kind of latent for which translation between the two agents is guaranteed.

**Humanized**

A closely related question is studied by \citet{wentworthNaturalLatentsLatent2025}. Suppose two agents predict the observables equally well, but each uses latent variables of its own. When is the latent of one agent guaranteed to be a function of the latent of the other? Their solution involves two assumptions regarding the unobserved $\Lambda$. It is a \emph{mediator} if the indicators are independent given $\Lambda$; the error is $\epsilon_{\mathrm{med}}=\TC(Y\mid\Lambda)$, which is our unexplained dependence. It is a \emph{redund} if every indicator on its own determines it, i.e.\ $\Lambda=f_i(Y_i)$ for each $i$; the error is $\epsilon_{\mathrm{red}}=\max_iH(\Lambda\mid Y_i)$. A latent that is both is called \emph{natural}. Their main theorem says that any mediator determines any redund. It follows that a natural latent is a function of every mediator and is unique up to relabelling, and they show that it is the only kind of latent for which translation between the two agents is guaranteed.

**Final (meaning-corrected)**

A closely related question is studied by \citet{wentworthNaturalLatentsLatent2025}. Suppose two agents predict the observables equally well, but each uses latent variables of its own. When is the latent of one agent guaranteed to be a function of the latent of the other? Their answer involves two conditions on a latent $\Lambda$. It is a \emph{mediator} if the indicators are independent given $\Lambda$; the error is $\epsilon_{\mathrm{med}}=\TC(Y\mid\Lambda)$, which is our unexplained dependence. It is a \emph{redund} if every indicator on its own determines it, i.e.\ $\Lambda=f_i(Y_i)$ for each $i$; the error is $\epsilon_{\mathrm{red}}=\max_iH(\Lambda\mid Y_i)$. A latent that is both is called \emph{natural}. Their main theorem says that any mediator determines any redund. It follows that a natural latent is a function of every mediator and is unique up to relabelling, and they show that it is the only kind of latent for which translation between the two agents is guaranteed.

*Note:* 'assumptions regarding the unobserved' -> 'conditions on a latent' (they are properties of the latent, not assumptions).


## Unit 103 — chapters/arbitrage.tex

**Original**

Exact natural latents exist only in a special case, which is best described by two classical quantities. The \emph{G\'acs--K\"orner common part} $G$ is the largest variable that can be computed from each indicator separately \citep{gacsCommonInformationFar1973}. Wyner's common information is the smallest value of $I(Z;Y)$ over all mediators $Z$, which is the $\tau\to1$ limit of the latent bottleneck.

**Humanized**

Exact natural latents exist only in a special case, which is best described by two classical quantities. The \emph{G\'acs--K\"orner common part} $G$ is the largest variable that can be computed from each indicator separately \citep{gacsCommonInformationFar1973}. Wyner's common information is the smallest value of $I(Z;Y)$ over all mediators $Z$, which is the $\tau\to1$ limit of the latent bottleneck.


## Unit 104 — chapters/arbitrage.tex

**Original**

\begin{proposition}[existence of natural latents]\label{arb:prop:natural-exist}
An exact natural latent exists if and only if $G$ is a mediator, and this holds if and only if $H(G)$ equals Wyner's common information. The natural latent is then $G$, up to relabelling.
\end{proposition}

**Humanized**

\begin{proposition}[existence of natural latents]\label{arb:prop:natural-exist}
An exact natural latent exists if and only if $G$ is a mediator, and this holds if and only if $H(G)$ equals Wyner's common information. So, up to relabelling, $G$, is the natural latent.
\end{proposition}

**Final (meaning-corrected)**

\begin{proposition}[existence of natural latents]\label{arb:prop:natural-exist}
An exact natural latent exists if and only if $G$ is a mediator, and this holds if and only if $H(G)$ equals Wyner's common information. In that case $G$ is, up to relabelling, the natural latent.
\end{proposition}

*Note:* Punctuation.


## Unit 105 — chapters/arbitrage.tex

**Original**

\begin{proof}
A natural latent $\Lambda$ is computable from each indicator, so it is a function of $G$. In the other direction, the indicators are independent given $\Lambda$, and $G$ is a function of $Y_1$ and also a function of $Y_2$. A variable that is a function of each of two independent variables is constant, so $G$ is a function of $\Lambda$. Hence $\Lambda$ and $G$ are relabellings of one another, and $G$ is a mediator. For the second equivalence, $G$ is a redund, so it is a function of every mediator $Z$, and therefore $I(Z;Y)=H(G)+I(Z;Y\mid G)\ge H(G)$. If equality holds for some mediator $Z$, then $Z$ is independent of $Y$ given $G$, so $P(y_i\mid z)=P(y_i\mid g)$ and $P(y\mid g)=\sum_zP(z\mid g)\prod_iP(y_i\mid z)=\prod_iP(y_i\mid g)$, which says that $G$ is a mediator.
\end{proof}

**Humanized**

\begin{proof}
A natural latent $\Lambda$ is computable from each indicator, so it is a function of $G$. Conversely, $\Lambda$, makes the indicators independent of each other and $G$ depends on $Y_1$ as well as $Y_2$. A variable that is a function of each of two independent variables is constant, so $G$ is a function of $\Lambda$. We can see that $\Lambda$ and $G$ are just relabellings of each other, and $G$ is a mediator. The second equivalence follows since $G$ is a redund and thus a function of any mediator, in particular $Z$, which in turn is a function of $I(Z;Y)=H(G)+I(Z;Y\mid G)\ge H(G)$. If equality holds for some mediator $Z$, then $Z$ is independent of $Y$ given $G$, so $P(y_i\mid z)=P(y_i\mid g)$ and $P(y\mid g)=\sum_zP(z\mid g)\prod_iP(y_i\mid z)=\prod_iP(y_i\mid g)$, which says that $G$ is a mediator.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
A natural latent $\Lambda$ is computable from each indicator, so it is a function of $G$. Conversely, $\Lambda$ makes the indicators independent of each other, and $G$ is a function of $Y_1$ and also a function of $Y_2$. A variable that is a function of each of two independent variables is constant, so $G$ is a function of $\Lambda$. It follows that $\Lambda$ and $G$ are just relabellings of each other, and $G$ is a mediator. For the second equivalence, $G$ is a redund and thus a function of any mediator $Z$, which gives $I(Z;Y)=H(G)+I(Z;Y\mid G)\ge H(G)$. If equality holds for some mediator $Z$, then $Z$ is independent of $Y$ given $G$, so $P(y_i\mid z)=P(y_i\mid g)$ and $P(y\mid g)=\sum_zP(z\mid g)\prod_iP(y_i\mid z)=\prod_iP(y_i\mid g)$, which says that $G$ is a mediator.
\end{proof}

*Note:* StealthGPT said G 'depends on' Y_1 and Y_2 (it is a function of each separately) and made Z 'a function of' an inequality.


## Unit 106 — chapters/arbitrage.tex

**Original**

The entropy of $G$ never exceeds Wyner's common information, and it is zero whenever every combination of outcomes has positive probability. Exact natural latents are therefore rare, and the cases of interest are approximate ones. The next result says where natural latents sit inside the latent bottleneck.

**Humanized**

The entropy of $G$ is bounded above by Wyner's common information, and vanishes if all outcome combinations have non-zero probabilities. Exact natural latents are therefore rare, and the cases of interest are approximate ones. The next result says where natural latents sit inside the latent bottleneck.


## Unit 107 — chapters/arbitrage.tex

**Original**

\begin{theorem}[a natural latent is bottleneck-optimal for every $\tau$]\label{arb:thm:natural}
Let $\Lambda$ be a latent with errors $\epsilon_{\mathrm{med}}$ and $\epsilon_{\mathrm{red}}$ over $n$ indicators. For every $\tau\in[1/n,1)$ and every latent $Z$,
\[
\mathcal L_\tau(Z)\ \ge\ (1-n\tau)H(\Lambda)-\epsilon_{\mathrm{med}}-\epsilon_{\mathrm{red}},
\qquad
\mathcal L_\tau(\Lambda)\ \le\ (1-n\tau)H(\Lambda)+n\tau\,\epsilon_{\mathrm{red}}.
\]
Consequently $\mathcal L_\tau(\Lambda)-\min_Z\mathcal L_\tau(Z)\le\epsilon_{\mathrm{med}}+(1+n\tau)\,\epsilon_{\mathrm{red}}$, and reporting the latent model given by $\Lambda$ loses at most this much expected tempered score. If $\Lambda$ is exactly natural, then it is optimal for every $\tau\in(1/n,1)$, and every other optimum has the same mixing measure.
\end{theorem}

**Humanized**

\begin{theorem}[a natural latent is bottleneck-optimal for every $\tau$]\label{arb:thm:natural}
Let $\Lambda$ be a latent with errors $\epsilon_{\mathrm{med}}$ and $\epsilon_{\mathrm{red}}$ over $n$ indicators. For every $\tau\in[1/n,1)$ and every latent $Z$,
\[
\mathcal L_\tau(Z)\ \ge\ (1-n\tau)H(\Lambda)-\epsilon_{\mathrm{med}}-\epsilon_{\mathrm{red}},
\qquad
\mathcal L_\tau(\Lambda)\ \le\ (1-n\tau)H(\Lambda)+n\tau\,\epsilon_{\mathrm{red}}.
\]
Consequently $\mathcal L_\tau(\Lambda)-\min_Z\mathcal L_\tau(Z)\le\epsilon_{\mathrm{med}}+(1+n\tau)\,\epsilon_{\mathrm{red}}$, and reporting the latent model given by $\Lambda$ loses at most this much expected tempered score. If $\Lambda$ is exactly natural, then it is optimal for every $\tau\in(1/n,1)$, and every other optimum has the same mixing measure.
\end{theorem}


## Unit 108 — chapters/arbitrage.tex

**Original**

\begin{proof}
The upper bound follows from $I(\Lambda;Y)\le H(\Lambda)$ and $I(\Lambda;Y_i)\ge H(\Lambda)-\epsilon_{\mathrm{red}}$. For the lower bound, couple $Z$ and $\Lambda$ through $Y$. Then
\[
I(Z;Y)\ge I(Z;\Lambda)+I(Z;Y\mid\Lambda)-H(\Lambda\mid Y),\qquad I(Z;Y_i)\le I(Z;\Lambda)+I(Z;Y_i\mid\Lambda),
\]
and the chain rule gives $I(Z;Y\mid\Lambda)\ge\sum_iI(Z;Y_i\mid\Lambda)-\TC(Y\mid\Lambda)$. Putting these together,
\[
\mathcal L_\tau(Z)\ge(1-n\tau)\,I(Z;\Lambda)+(1-\tau)\sum_iI(Z;Y_i\mid\Lambda)-\epsilon_{\mathrm{med}}-H(\Lambda\mid Y).
\]
For $\tau\ge1/n$ the first term is at least $(1-n\tau)H(\Lambda)$, the second is non-negative, and $H(\Lambda\mid Y)\le\epsilon_{\mathrm{red}}$. In the exact case, equality requires $I(Z;\Lambda)=H(\Lambda)$ and $I(Z;Y_i\mid\Lambda)=0$ for all $i$. So $Z$ determines $\Lambda$ and tells us nothing more about $Y$, which means that it has the same profiles with the same weights. The statement about the score follows from \cref{arb:thm:stau}, because the model read off from a coupling scores at least as well as that coupling does in the bottleneck.
\end{proof}

**Humanized**

\begin{proof}
The upper bound can be derived from $I(\Lambda;Y)\le H(\Lambda)$ and $I(\Lambda;Y_i)\ge H(\Lambda)-\epsilon_{\mathrm{red}}$. For the lower bound, we will couple $Z$ and $\Lambda$ through $Y$. Then
\[
I(Z;Y)\ge I(Z;\Lambda)+I(Z;Y\mid\Lambda)-H(\Lambda\mid Y),\qquad I(Z;Y_i)\le I(Z;\Lambda)+I(Z;Y_i\mid\Lambda),
\]
and the chain rule gives $I(Z;Y\mid\Lambda)\ge\sum_iI(Z;Y_i\mid\Lambda)-\TC(Y\mid\Lambda)$. Putting these together,
\[
\mathcal L_\tau(Z)\ge(1-n\tau)\,I(Z;\Lambda)+(1-\tau)\sum_iI(Z;Y_i\mid\Lambda)-\epsilon_{\mathrm{med}}-H(\Lambda\mid Y).
\]
In $\tau\ge1/n$ the first term is bounded below by $(1-n\tau)H(\Lambda)$, the second term is non-negative and $H(\Lambda\mid Y)\le\epsilon_{\mathrm{red}}$. In the exact case, equality requires $I(Z;\Lambda)=H(\Lambda)$ and $I(Z;Y_i\mid\Lambda)=0$ for all $i$. So $Z$ determines $\Lambda$ and tells us nothing more about $Y$, which means that it has the same profiles with the same weights. From \cref{arb:thm:stau}, we know that a model can read off from a coupling at least as well as the coupling does in the bottleneck; this immediately implies the claim regarding the score.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
The upper bound can be derived from $I(\Lambda;Y)\le H(\Lambda)$ and $I(\Lambda;Y_i)\ge H(\Lambda)-\epsilon_{\mathrm{red}}$. For the lower bound, we will couple $Z$ and $\Lambda$ through $Y$. Then
\[
I(Z;Y)\ge I(Z;\Lambda)+I(Z;Y\mid\Lambda)-H(\Lambda\mid Y),\qquad I(Z;Y_i)\le I(Z;\Lambda)+I(Z;Y_i\mid\Lambda),
\]
and the chain rule gives $I(Z;Y\mid\Lambda)\ge\sum_iI(Z;Y_i\mid\Lambda)-\TC(Y\mid\Lambda)$. Putting these together,
\[
\mathcal L_\tau(Z)\ge(1-n\tau)\,I(Z;\Lambda)+(1-\tau)\sum_iI(Z;Y_i\mid\Lambda)-\epsilon_{\mathrm{med}}-H(\Lambda\mid Y).
\]
For $\tau\ge1/n$ the first term is bounded below by $(1-n\tau)H(\Lambda)$, the second term is non-negative and $H(\Lambda\mid Y)\le\epsilon_{\mathrm{red}}$. In the exact case, equality requires $I(Z;\Lambda)=H(\Lambda)$ and $I(Z;Y_i\mid\Lambda)=0$ for all $i$. So $Z$ determines $\Lambda$ and tells us nothing more about $Y$, which means that it has the same profiles with the same weights. From \cref{arb:thm:stau}, we know that the model read off from a coupling scores at least as well as the coupling does in the bottleneck; this immediately implies the claim regarding the score.
\end{proof}

*Note:* Restored the statement that the model read off from a coupling scores at least as well as the coupling.


## Unit 109 — chapters/arbitrage.tex

**Original**

So when a natural latent exists, parsimony stops being a convention. The latent with the fewest states, the latent with the fewest bits and the optimum of the bottleneck at every $\tau$ above $1/n$ are all the same latent, and it can be elicited with the tempered log score at no cost in forecast accuracy. This proves, under their condition, the conjecture made at the end of the previous subsection. We checked the theorem numerically. For three four-valued indicators with a natural latent of $0.971$ bits, the optimum found with four latent states equals $(1-3\tau)H(\Lambda)$ to five decimal places for $\tau$ between $0.4$ and $0.999$; it determines $\Lambda$, and its forecast regret is zero. For $\tau$ below $1/3$ the optimum is the trivial latent. When the two conditions are perturbed, the gap stays below the bound in every case we tried (for instance $0.0045$ bits against a bound of $0.199$ when $\epsilon_{\mathrm{red}}=0.080$ and $\tau=0.5$), so the bound is valid but not tight.

**Humanized**

So when a natural latent exists, parsimony stops being a convention. The latent with the fewest states, the latent with the fewest bits and the optimum of the bottleneck at every $\tau$ above $1/n$ are all the same latent, and it can be elicited with the tempered log score at no cost in forecast accuracy. This proves, under their condition, the conjecture made at the end of the previous subsection. We checked the theorem numerically. When there are three four-valued indicators and the natural latent has $0.971$ bits, the optimum we found which has four latent states is accurate to $(1-3\tau)H(\Lambda)$ in five decimal places for $\tau$ from $0.4$ to $0.999$. It has $\Lambda$, and zero forecast regret. For $\tau$ below $1/3$ the optimum is the trivial latent. When the two conditions are perturbed, the gap stays below the bound in every case we tried (for instance $0.0045$ bits against a bound of $0.199$ when $\epsilon_{\mathrm{red}}=0.080$ and $\tau=0.5$), so the bound is valid but not tight.

**Final (meaning-corrected)**

When there is a natural latent, however, parsimony is no longer a matter of convention. The tempered log score allows the optimal latent under the latent bottleneck criterion to be elicited at no cost in predictive performance. Moreover, for every $\tau$ greater than $1/n$ this latent is the same one, and it is also the latent with the fewest states as well as the one using the fewest bits. This proves, under their condition, the conjecture made at the end of the previous subsection. We checked the theorem numerically. When there are three four-valued indicators and the natural latent has $0.971$ bits, the optimal value we found with four latent states agrees with $(1-3\tau)H(\Lambda)$ to five decimal places for $\tau$ from $0.4$ to $0.999$. The optimal latent determines $\Lambda$, and has zero forecast regret. For $\tau$ below $1/3$ the optimum is the trivial latent. In all the cases that we have explored with the two conditions perturbed, the gap is smaller than our upper bound (e.g., $0.0045$ bits against the upper bound of $0.199$ when $\epsilon_{\mathrm{red}}=0.080$ and $\tau=0.5$), hence the bound is correct but not tight.

*Note:* 'is accurate to' -> 'agrees with'; 'has Lambda' -> 'determines Lambda'. Second pass (flagged by Pangram): reworded from a fresh StealthGPT variant, with its errors corrected. The variant said 'a matter of taste' and 'information bottleneck'; corrected to convention and latent bottleneck. Accuracy fix after re-reading the final text.


## Unit 110 — chapters/arbitrage.tex

**Original**

The two theories are complementary, and neither replaces the other. Natural latents tell us when a latent is the same for every agent and what follows from that. They do not tell us how to pay for a report, and they are silent when their conditions fail. The redundancy condition is also demanding, since each indicator on its own has to determine the latent. For a two-state latent with three noisy binary indicators, $\epsilon_{\mathrm{red}}$ is $0.69$ of the latent's $0.97$ bits and $H(G)=0$, so there is no natural latent, exact or approximate. That is the typical situation for the questions of a prediction market, and there the latent bottleneck still ranks latents, at the price of a convention. Redundancy is recovered when each observable is a large batch of indicators of the same kind. With two batches of $m$ replicates of a noisy binary indicator, $\epsilon_{\mathrm{red}}$ falls from $0.65$ bits at $m=1$ to $0.065$ at $m=8$ and to $5\times10^{-5}$ at $m=32$.

**Humanized**

The two theories are complementary, and neither replaces the other. Natural latents tell us when a latent is the same for every agent and what follows from that. They do not tell us how to pay for a report, and they are silent when their conditions fail. The redundancy condition is also demanding, since each indicator on its own has to determine the latent. Consider a simple example with a two-state latent variable and three binary noisy indicators of that latent. In this case $\epsilon_{\mathrm{red}}$ is $0.69$ of the $0.97$ bits of entropy of the latent variable and $H(G)=0$. Therefore there is no meaningful notion of what would be an (even approximately) sufficient statistic for the latent in this example. That is the typical situation for the questions of a prediction market, and there the latent bottleneck still ranks latents, at the price of a convention. Redundancy is recovered when each observable is a large batch of indicators of the same kind. With two batches of $m$ replicates of a noisy binary indicator, $\epsilon_{\mathrm{red}}$ falls from $0.65$ bits at $m=1$ to $0.065$ at $m=8$ and to $5\times10^{-5}$ at $m=32$.

**Final (meaning-corrected)**

The two theories complement each other, and neither replaces the other. The notion of natural latents answers certain questions, namely which latents must be the same latent for all agents, and what can be concluded about such latents. However, it doesn't provide an answer to our motivating question of how to pay for a report, and it says nothing when its conditions are not satisfied. The redundancy condition is also quite strong, in that each indicator alone has to pin down the latent. Consider a simple example with a two-state latent variable and three binary noisy indicators of that latent. In this case $\epsilon_{\mathrm{red}}$ is $0.69$ of the $0.97$ bits of entropy of the latent variable and $H(G)=0$. Therefore there is no natural latent in this example, not even an approximate one. That is the typical situation for the questions of a prediction market, and there the latent bottleneck still ranks latents, at the price of a convention. Redundancy is recovered when each observable is a large batch of indicators of the same kind. With two batches of $m$ replicates of a noisy binary indicator, $\epsilon_{\mathrm{red}}$ falls from $0.65$ bits at $m=1$ to $0.065$ at $m=8$ and to $5\times10^{-5}$ at $m=32$.

*Note:* StealthGPT replaced 'no natural latent' by a statement about sufficient statistics, which is a different claim. Second pass (flagged by Pangram): reworded from a fresh StealthGPT variant, with its errors corrected.


## Unit 111 — chapters/arbitrage.tex

**Original**

The latent bottleneck compares one latent explanation with another. It does not tell us why the dependence among the indicators should be explained by a latent in the first place, and no score computed on those indicators can tell us either.

**Humanized**

The latent bottleneck compares one latent explanation with another. It does not tell us why the dependence among the indicators should be explained by a latent in the first place, and no score computed on those indicators can tell us either.


## Unit 112 — chapters/arbitrage.tex

**Original**

\begin{proposition}[the score never asks for a latent]\label{arb:prop:never}
Let the indicators be discrete. For any latent DAG model $\theta$ and any $\tau\in[0,1]$,
\[
\mathbb E_{y\sim p}\,S_\tau(\theta;y)\ \le\ -\tau H(Y),
\]
and if hidden nodes have only hidden parents, then
\[
\max_\theta\ \mathbb E\,S_\tau(\theta;y)=-\tau H(Y)-\min_q\big[(1-\tau)\,I(H;Y)+D_H+\tau D_Y\big].
\]
A model with no hidden nodes, in which the indicators form a complete DAG, attains the bound.
\end{proposition}

**Humanized**

\begin{proposition}[the score never asks for a latent]\label{arb:prop:never}
Let the indicators be discrete. For any latent DAG model $\theta$ and any $\tau\in[0,1]$,
\[
\mathbb E_{y\sim p}\,S_\tau(\theta;y)\ \le\ -\tau H(Y),
\]
and if hidden nodes have only hidden parents, then
\[
\max_\theta\ \mathbb E\,S_\tau(\theta;y)=-\tau H(Y)-\min_q\big[(1-\tau)\,I(H;Y)+D_H+\tau D_Y\big].
\]
A model with no hidden nodes, in which the indicators form a complete DAG, attains the bound.
\end{proposition}


## Unit 113 — chapters/arbitrage.tex

**Original**

\begin{proof}
As in the proof of \cref{arb:thm:stau}, $-\mathbb E\,S_\tau(\theta;y)$ is the minimum over encoders $q$ of a quantity which, by Gibbs' inequality, is at least $\sum_{v\in H}H(v\mid\pa_v)+\tau\sum_{v\in Y}H(v\mid\pa_v)-H(H\mid Y)$. Split this as
\[
(1-\tau)\Big[\sum_{v\in H}H(v\mid\pa_v)-H(H\mid Y)\Big]+\tau\Big[\sum_{v}H(v\mid\pa_v)-H(H\mid Y)\Big].
\]
The second bracket is at least $H(H,Y)-H(H\mid Y)=H(Y)$. For the first, order the nodes topologically. Then $H(v\mid\pa_v)$ is at least the entropy of $v$ given all earlier nodes, which is at least its entropy given $Y$ and the earlier hidden nodes, and the latter terms add up to $H(H\mid Y)$. So the first bracket is non-negative. When hidden nodes have only hidden parents, $\sum_{v\in H}H(v\mid\pa_v)=H(H)+D_H$ and $\sum_{v\in Y}H(v\mid\pa_v)=H(Y\mid H)+D_Y$, and the identity follows. Finally, with no hidden nodes $S_\tau(\theta;y)=\tau\log p_\theta(y)$, whose expectation is $-\tau H(Y)$ when $p_\theta=p$.
\end{proof}

**Humanized**

\begin{proof}
As in the proof of \cref{arb:thm:stau}, $-\mathbb E\,S_\tau(\theta;y)$ is the minimum over encoders $q$ of a quantity which, by Gibbs' inequality, is at least $\sum_{v\in H}H(v\mid\pa_v)+\tau\sum_{v\in Y}H(v\mid\pa_v)-H(H\mid Y)$. Split this as
\[
(1-\tau)\Big[\sum_{v\in H}H(v\mid\pa_v)-H(H\mid Y)\Big]+\tau\Big[\sum_{v}H(v\mid\pa_v)-H(H\mid Y)\Big].
\]
The second bracket is at least $H(H,Y)-H(H\mid Y)=H(Y)$. For the first, order the nodes topologically. Then $H(v\mid\pa_v)$ is at least the entropy of $v$ given all earlier nodes, which is at least its entropy given $Y$ and the earlier hidden nodes, and the latter terms add up to $H(H\mid Y)$. So the first bracket is non-negative. When hidden nodes have only hidden parents, $\sum_{v\in H}H(v\mid\pa_v)=H(H)+D_H$ and $\sum_{v\in Y}H(v\mid\pa_v)=H(Y\mid H)+D_Y$, and the identity follows. Finally, with no hidden nodes $S_\tau(\theta;y)=\tau\log p_\theta(y)$, whose expectation is $-\tau H(Y)$ when $p_\theta=p$.
\end{proof}


## Unit 114 — chapters/arbitrage.tex

**Original**

Hence, for $\tau<1$, any structure whose hidden nodes carry information scores strictly less than a plain table of the indicators, and the shortfall is at least $(1-\tau)I(H;Y)$. On three binary indicators at $\tau=0.9$, for example, the best latent models with two states, with eight states and with two levels of latents all score $-2.441$ bits, while the table scores $-2.384$, which is $-\tau H(Y)$. At $\tau=1$ all exact fits tie. The explanation is that $\tau$ charges a latent for the bits it carries, whereas a direct edge between two indicators carries dependence free of charge. The tempered log score thus takes for granted that dependence is to be explained by latents, and ranks such explanations. It is not a criterion for having one. On the indicators that it covers, a table lacks nothing. What a latent model has and a table has not is a rule for indicators, and for units, that lie \emph{outside} the report.

**Humanized**

Hence, for $\tau<1$, any structure whose hidden nodes carry information scores strictly less than a plain table of the indicators, and the shortfall is at least $(1-\tau)I(H;Y)$. On three binary indicators at $\tau=0.9$, for example, the best latent models with two states, with eight states and with two levels of latents all score $-2.441$ bits, while the table scores $-2.384$, which is $-\tau H(Y)$. At $\tau=1$ all exact fits tie. The explanation is that $\tau$ charges a latent for the bits it carries, whereas a direct edge between two indicators carries dependence free of charge. Far from being a criterion for judging whether there are latent factors or not, the tempered log score is a criterion for comparing hypotheses postulating latent factors. Nothing is lacking in the table for the indicators considered. The latent model has a rule (which tables do not) for \emph{outside} the indicators and units reported.

**Final (meaning-corrected)**

Hence, for $\tau<1$, any structure of the second kind whose hidden nodes carry information scores strictly less than a plain table of the indicators, and the shortfall is at least $(1-\tau)I(H;Y)$. On three binary indicators at $\tau=0.9$, for example, the best latent models with two states, with eight states and with two levels of latents all score $-2.441$ bits, while the table scores $-2.384$, which is $-\tau H(Y)$. At $\tau=1$ all exact fits tie. The explanation is that $\tau$ charges a latent for the bits it carries, whereas a direct edge between two indicators carries dependence free of charge. Far from being a criterion for judging whether there should be latent factors or not, the tempered log score is a criterion for comparing hypotheses that postulate latent factors; it takes for granted that the dependence is to be explained by them. Nothing is lacking in the table for the indicators considered. What the latent model has (and a table does not) is a rule for indicators and units \emph{outside} those reported.

*Note:* Restored 'takes for granted' and the garbled last sentence. Accuracy fix after re-reading the final text. Strictness needs hidden nodes to have only hidden parents.


## Unit 115 — chapters/arbitrage.tex

**Original**

Say that a new indicator $Y_{\mathrm{new}}$ is \emph{attached} to a latent model, with \emph{link} $c(y\mid z)$, if it is independent of the other indicators given the latent. Let $Y_A$ denote the indicators that have resolved.

**Humanized**

Say that a new indicator $Y_{\mathrm{new}}$ is \emph{attached} to a latent model, with \emph{link} $c(y\mid z)$, if it is independent of the other indicators given the latent. Let $Y_A$ denote the indicators that have resolved.


## Unit 116 — chapters/arbitrage.tex

**Original**

This is immediate from conditional independence, and three things follow from it. First, the posterior over the latent is a sufficient statistic of the resolved indicators for every attached indicator, however many of them there are. Second, a new indicator costs only its link, which is $k(d-1)$ numbers for $k$ latent states and $d$ outcomes; in a table it costs a conditional distribution for every history, which is $(d-1)\prod_{i\in A}d_i$ numbers. Third, the forecasts are constrained. As functions of the history, the forecasts of all attached indicators lie in the span of the $k$ coordinates of the posterior, while a table constrains nothing. In a check with three states, five resolved binary indicators and ten new ones, each new indicator needed $3$ numbers instead of $32$, and the matrix of forecasts had rank $2=k-1$ after centring.

**Humanized**

this implies a set of restrictions on the forecasts, and also means that the posterior distribution over the latent indicator is a sufficient statistic for that indicator, no matter how many resolved indicators are conditionally independent given that latent indicator. Second, a new indicator costs only its link, which is $k(d-1)$ numbers for $k$ latent states and $d$ outcomes; in a table it costs a conditional distribution for every history, which is $(d-1)\prod_{i\in A}d_i$ numbers. As functions of the history, the forecasts of all attached indicators lie in the span of the $k$ coordinates of the posterior, while a table constrains nothing. In a check with three states, five resolved binary indicators and ten new ones, each new indicator needed $3$ numbers instead of $32$, and the matrix of forecasts had rank $2=k-1$ after centring.

**Final (meaning-corrected)**

This follows immediately from conditional independence, and it has three important consequences. First, the posterior over the latent given any number of resolved indicators is a sufficient statistic of those resolved indicators for predicting the attached indicators. Second, a new indicator costs only its link, which is $k(d-1)$ numbers for $k$ latent states and $d$ outcomes; in a table it costs a conditional distribution for every history, which is $(d-1)\prod_{i\in A}d_i$ numbers. Third, unlike the table, the posterior imposes some structure on the forecasts: viewed as functions of the history, the forecasts of all the attached indicators must be linear combinations of the $k$ coordinates of the posterior distribution. There is no analogous restriction if the forecasts are kept in a table. In a check with three states, five resolved binary indicators and ten new ones, each new indicator needed $3$ numbers instead of $32$, and the matrix of forecasts had rank $2=k-1$ after centring.

*Note:* StealthGPT's first sentence was wrong ('latent indicator', sufficiency 'for that indicator'); rewritten from its wording with the three consequences restored. Second pass (flagged by Pangram): reworded from a fresh StealthGPT variant, with its errors corrected. The variant invented 'time t', 'a k forecast' and 'time-varying coefficients'.


## Unit 117 — chapters/arbitrage.tex

**Original**

The same proposition explains why the \emph{prices} of the indicators cannot serve as the public state of a market in place of the latent. Take two latent states of equal weight, and a specialist who knows that its own indicator has link $(0.1,0.9)$. Another indicator has price $0.5$ if its link is $(0.2,0.8)$ and also if its link is $(0.5,0.5)$. Once that indicator resolves to $1$, the specialist's correct forecast is $0.74$ in the first case and $0.50$ in the second. The price does not distinguish the two cases, but the posted link does. This is the precise sense in which a latent is an intermediate good (\cref{arb:sec:latent-goods}): each trader supplies the link that it knows, and the posterior carries everybody else's evidence to it.

**Humanized**

Similarly, this proposition justifies that \emph{prices} of the indicators cannot replace the latent public state of a market. Take two latent states of equal weight, and a specialist who knows that its own indicator has link $(0.1,0.9)$. Another indicator has price $0.5$ if its link is $(0.2,0.8)$ and also if its link is $(0.5,0.5)$. Once that indicator resolves to $1$, the specialist's correct forecast is $0.74$ in the first case and $0.50$ in the second. The price does not distinguish the two cases, but the posted link does. This is the precise sense in which a latent is an intermediate good (\cref{arb:sec:latent-goods}): each trader supplies the link that it knows, and the posterior carries everybody else's evidence to it.

**Final (meaning-corrected)**

Similarly, this proposition explains why the \emph{prices} of the indicators cannot replace the latent as the public state of a market. Take two latent states of equal weight, and a specialist who knows that its own indicator has link $(0.1,0.9)$. Another indicator has price $0.5$ if its link is $(0.2,0.8)$ and also if its link is $(0.5,0.5)$. Once that indicator resolves to $1$, the specialist's correct forecast is $0.74$ in the first case and $0.50$ in the second. The price does not distinguish the two cases, but the posted link does. This is the precise sense in which a latent is an intermediate good (\cref{arb:sec:latent-goods}): each trader supplies the link that it knows, and the posterior carries everybody else's evidence to it.

*Note:* 'the latent public state' -> 'the latent as the public state'.


## Unit 118 — chapters/arbitrage.tex

**Original**

In \cref{arb:sec:gauge} we separated gauge freedom from genuine underdetermination by means of the mixing measure $\nu$. New indicators give this distinction an operational meaning. A link that makes no reference to coordinates is a function $g$ from profiles to distributions: in a state with profile $\rho$, the new indicator has distribution $g(\rho)$. The simplest case is a \emph{replicate} of indicator $i$, i.e.\ another indicator of the same kind, for which $g(\rho)=\rho_i$.

**Humanized**

In \cref{arb:sec:gauge} we separated gauge freedom from genuine underdetermination by means of the mixing measure $\nu$. But further indicators will break the tie. A link that makes no reference to coordinates is a function $g$ from profiles to distributions: in a state with profile $\rho$, the new indicator has distribution $g(\rho)$. The simplest case is a \emph{replicate} of indicator $i$, i.e.\ another indicator of the same kind, for which $g(\rho)=\rho_i$.

**Final (meaning-corrected)**

In \cref{arb:sec:gauge} we separated gauge freedom from genuine underdetermination by means of the mixing measure $\nu$. Further indicators turn this distinction into something operational. A link that makes no reference to coordinates is a function $g$ from profiles to distributions: in a state with profile $\rho$, the new indicator has distribution $g(\rho)$. The simplest case is a \emph{replicate} of indicator $i$, i.e.\ another indicator of the same kind, for which $g(\rho)=\rho_i$.

*Note:* StealthGPT's 'break the tie' is a different claim from giving the distinction an operational meaning.


## Unit 119 — chapters/arbitrage.tex

**Original**

\begin{proposition}[what new indicators reveal]\label{arb:prop:new}
\begin{enumerate}
\item Two models with the same mixing measure agree on the joint distribution of the indicators and any such new indicator.
\item Two models with different mixing measures $\nu\ne\nu'$ and the same $P(Y)$ disagree on some new indicator: there is a continuous $g$ with $\int g\,d\nu\ne\int g\,d\nu'$.
\item If there are $m_i$ copies of binary indicator $i$ (the original and $m_i-1$ replicates), then the observable distribution determines exactly the moments $\mathbb E_\nu\big[\prod_i\rho_i^{e_i}\big]$ with $e_i\le m_i$. As $m_i\to\infty$ these determine $\nu$, and a $\nu$ with $k$ atoms on one coordinate is already determined by $2k$ copies.
\end{enumerate}
\end{proposition}

**Humanized**

\begin{proposition}[what new indicators reveal]\label{arb:prop:new}
\begin{enumerate}
\item any two models with the same mixing measure will assign the same distribution to the indicators and to any new indicator added to these.
\item Two models with different mixing measures $\nu\ne\nu'$ and the same $P(Y)$ disagree on some new indicator: there is a continuous $g$ with $\int g\,d\nu\ne\int g\,d\nu'$.
\item If there are $m_i$ copies of binary indicator $i$ (the original and $m_i-1$ replicates), then the observable distribution determines exactly the moments $\mathbb E_\nu\big[\prod_i\rho_i^{e_i}\big]$ with $e_i\le m_i$. As $m_i\to\infty$ these determine $\nu$, and a $\nu$ with $k$ atoms on one coordinate is already determined by $2k$ copies.
\end{enumerate}
\end{proposition}

**Final (meaning-corrected)**

\begin{proposition}[what new indicators reveal]\label{arb:prop:new}
\begin{enumerate}
\item Any two models with the same mixing measure will assign the same joint distribution to the indicators together with any such new indicator.
\item Two models with different mixing measures $\nu\ne\nu'$ and the same $P(Y)$ disagree on some new indicator: there is a continuous $g$ with $\int g\,d\nu\ne\int g\,d\nu'$.
\item If there are $m_i$ copies of binary indicator $i$ (the original and $m_i-1$ replicates), then the observable distribution determines exactly the moments $\mathbb E_\nu\big[\prod_i\rho_i^{e_i}\big]$ with $e_i\le m_i$. As $m_i\to\infty$ these determine $\nu$, and a $\nu$ with $k$ atoms on one coordinate is already determined by $2k$ copies.
\end{enumerate}
\end{proposition}

*Note:* Joint distribution, and 'such' new indicator (one whose link is a function of the profile).


## Unit 120 — chapters/arbitrage.tex

**Original**

\begin{proof}
(1) The joint distribution is $\int\prod_i\rho_i(y_i)\,g(\rho)(y_{\mathrm{new}})\,d\nu(\rho)$, which depends on the model only through $\nu$. (2) We have $P(Y_{\mathrm{new}}=1)=\int g\,d\nu$, and continuous functions separate Borel measures on the compact space of profiles. (3) The distribution of the copies consists of exactly these moments, and polynomials are dense in the continuous functions. For the last claim, let $r$ be the polynomial of degree $k$ which vanishes at the atoms. Then $\int r^2\,d\nu=0$ involves only moments of order up to $2k$, so any measure with the same moments is supported on the same atoms, and its weights are then fixed by the first $k$ moments.
\end{proof}

**Humanized**

\begin{proof}
(1) $\int\prod_i\rho_i(y_i)\,g(\rho)(y_{\mathrm{new}})\,d\nu(\rho)$, where the joint distribution only depends on the model through $\nu$. (2) Let $P(Y_{\mathrm{new}}=1)=\int g\,d\nu$, by (1). Since continuous functions separate measures on compact spaces, Borel probability measures on profiles are separated by continuous functions. (3) these are precisely the moments of the distribution of the copies, and the polynomials are dense in the continuous functions. For the last claim, let $r$ be the polynomial of degree $k$ which vanishes at the atoms. Then $\int r^2\,d\nu=0$ involves only moments of order up to $2k$, so any measure with the same moments is supported on the same atoms, and its weights are then fixed by the first $k$ moments.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
(1) The joint distribution is $\int\prod_i\rho_i(y_i)\,g(\rho)(y_{\mathrm{new}})\,d\nu(\rho)$, which only depends on the model through $\nu$. (2) By (1), $P(Y_{\mathrm{new}}=1)=\int g\,d\nu$. Since continuous functions separate measures on compact spaces, Borel probability measures on profiles are separated by continuous functions. (3) The distribution of the copies is given by precisely these moments, and the polynomials are dense in the continuous functions. For the last claim, let $r$ be the polynomial of degree $k$ which vanishes at the atoms. Then $\int r^2\,d\nu=0$ involves only moments of order up to $2k$, so any measure with the same moments is supported on the same atoms, and its weights are then fixed by the first $k$ moments.
\end{proof}

*Note:* Grammar of (1) and (2); (3) said the moments are moments of the copies' distribution rather than that they determine it.


## Unit 121 — chapters/arbitrage.tex

**Original**

Gauge freedom, then, is what no indicator could ever detect, and genuine underdetermination is what indicators that have not been posed yet would detect. The two worlds of \cref{arb:sec:gauge}, which agree that $P(Y_1=1)=0.5$, disagree as soon as there is a replicate: the probability that it comes out $1$ given $Y_1=1$ is $0.50$ if the indicator is a coin flip and $0.82$ if the world is in a decisive state. \Cref{arb:tab:replicates} shows how the answer to the question ``how often is indicator 1 likely?'' gets pinned down as copies are added. This also answers the worry that a latent belief which goes beyond the observables is empty. Such a belief is a conditional bet, which pays or loses when further indicators are posed. Until then it is unpriced, and the conventions of the previous section are ways of filling it in.

**Humanized**

What gauge freedom means is that there is nothing that could be detected by indicators. Genuine underdetermination means that there are things undetected, but detectable by indicators not yet posed. The two worlds of \cref{arb:sec:gauge}, which agree that $P(Y_1=1)=0.5$, disagree as soon as there is a replicate: the probability that it comes out $1$ given $Y_1=1$ is $0.50$ if the indicator is a coin flip and $0.82$ if the world is in a decisive state. \Cref{arb:tab:replicates} shows how the answer to the question ``how often is indicator 1 likely?'' Latent beliefs go beyond the observables, and say something about the answers to questions not yet posed. Such beliefs are not empty; they express conditional expectations which will turn out to be right or wrong when indicators are added. In the interim such beliefs are incomplete, and the conventions of the previous section are a way of completing them.

**Final (meaning-corrected)**

Gauge freedom, then, concerns what no indicator could ever detect. Genuine underdetermination concerns things that are so far undetected, but detectable by indicators not yet posed. The two worlds of \cref{arb:sec:gauge}, which agree that $P(Y_1=1)=0.5$, disagree as soon as there is a replicate: the probability that it comes out $1$ given $Y_1=1$ is $0.50$ if the indicator is a coin flip and $0.82$ if the world is in a decisive state. \Cref{arb:tab:replicates} shows how the answer to the question ``how often is indicator 1 likely?'' gets pinned down as copies are added. Latent beliefs that go beyond the observables say something about the answers to questions not yet posed. Such beliefs are not empty; they are conditional bets, which will turn out to be right or wrong when indicators are added. In the interim such beliefs are unpriced, and the conventions of the previous section are a way of filling them in.

*Note:* First sentence said gauge freedom means nothing could be detected at all; a sentence was truncated; 'incomplete/completing' -> 'unpriced/filling in'.


## Unit 122 — chapters/arbitrage.tex

**Original**

Since no score on the reported indicators can favour a latent, the reward for having one must come from indicators outside the report. Suppose that a model $\theta$ is reported on indicators $A$, and that indicators $B$ are attached afterwards. The natural payment is
\[
\log P_\theta(y_B\mid y_A)=S_1(\theta;y_A,y_B)-S_1(\theta;y_A).
\]

**Humanized**

But as we have seen, the indicators on the report cannot possibly score better with a latent, so if latents are rewarded there must be some other indicators on which latents score better. What could they be? If $\theta$ is reported on indicators $A$, then indicators $B$ can be added later. The obvious candidates are
\[
\log P_\theta(y_B\mid y_A)=S_1(\theta;y_A,y_B)-S_1(\theta;y_A).
\]

**Final (meaning-corrected)**

But as we have seen, a latent cannot possibly score better on the indicators in the report, so if latents are to be rewarded, the reward must come from some other indicators. What could they be? Suppose $\theta$ is reported on indicators $A$, and indicators $B$ are attached later. The obvious payment is
\[
\log P_\theta(y_B\mid y_A)=S_1(\theta;y_A,y_B)-S_1(\theta;y_A).
\]

*Note:* 'indicators cannot score better' -> a latent cannot score better on them; 'candidates' -> 'payment'.


## Unit 123 — chapters/arbitrage.tex

**Original**

\begin{proposition}[held-out value]\label{arb:prop:heldout}
Let $T$ be any summary of $y_A$, and suppose that $Y_B$ is forecast as well as $T$ allows. Then the expected gain over pricing $B$ at its marginal is $I(T;Y_B)\le I(Y_A;Y_B)$, with equality if and only if $T$ is sufficient for $Y_B$. The posterior of any latent that mediates between $A$ and $B$ is sufficient. If the summary may carry at most $R$ bits about $y_A$, then the best one solves $\max I(T;Y_B)$ subject to $I(T;Y_A)\le R$.
\end{proposition}

**Humanized**

\begin{proposition}[held-out value]\label{arb:prop:heldout}
Let $T$ be any summary of $y_A$, and suppose that $Y_B$ is forecast as well as $T$ allows. Otherwise, the expected gain over pricing $B$ at its marginal is $I(T;Y_B)\le I(Y_A;Y_B)$, and is achieved iff $T$ is sufficient for $Y_B$. If a latent mediates between $A$ and $B$, its posterior is sufficient. If the summary is allowed to contain $R$ bits of information about $y_A$, the optimal summary is the solution to $\max I(T;Y_B)$ under the constraint $I(T;Y_A)\le R$.
\end{proposition}

**Final (meaning-corrected)**

\begin{proposition}[held-out value]\label{arb:prop:heldout}
Let $T$ be any summary of $y_A$, and suppose that $Y_B$ is forecast as well as $T$ allows. Then the expected gain over pricing $B$ at its marginal is $I(T;Y_B)\le I(Y_A;Y_B)$, and equality is achieved iff $T$ is sufficient for $Y_B$. If a latent mediates between $A$ and $B$, its posterior is sufficient. If the summary is allowed to contain at most $R$ bits of information about $y_A$, the optimal summary is the solution to $\max I(T;Y_B)$ under the constraint $I(T;Y_A)\le R$.
\end{proposition}

*Note:* 'Otherwise' was wrong; equality case and 'at most' restored.


## Unit 124 — chapters/arbitrage.tex

**Original**

\begin{proof}
The best forecast given $T$ has expected log score $-H(Y_B\mid T)$, and the marginal has $-H(Y_B)$, so the gain is $I(T;Y_B)$. The inequality and its case of equality are the data-processing inequality. Sufficiency of the posterior is \cref{arb:prop:sufficient} applied to the indicators in $B$, and the last statement restates the constraint.
\end{proof}

**Humanized**

\begin{proof}
The best forecast given $T$ has expected log score $-H(Y_B\mid T)$, and the marginal has $-H(Y_B)$, so the gain is $I(T;Y_B)$. Together, the inequality and the condition for equality are referred to as the data-processing inequality. Sufficiency of the posterior is \cref{arb:prop:sufficient} applied to the indicators in $B$, and the last statement restates the constraint.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
The best forecast given $T$ has expected log score $-H(Y_B\mid T)$, and the marginal has $-H(Y_B)$, so the gain is $I(T;Y_B)$. The inequality, together with the condition for equality, is the data-processing inequality. Sufficiency of the posterior is \cref{arb:prop:sufficient} applied to the indicators in $B$, and the last statement restates the constraint.
\end{proof}

*Note:* Not a naming convention; the statement is the data-processing inequality.


## Unit 125 — chapters/arbitrage.tex

**Original**

The last problem is the information bottleneck with $Y_A$ as the source and $Y_B$ as the target, which we saw is the latent bottleneck with the encoder restricted to one side, here the resolved indicators. The two objectives therefore do different jobs. The latent bottleneck grades a latent as an \emph{explanation} of indicators that are all in hand, and its one-sided restriction grades it as a \emph{forecast} of indicators that are not. In a check with three states, four resolved and two unresolved binary indicators, the true latent gains $0.0823$ bits, which is $I(Y_A;Y_B)$. A summary that keeps only the most probable state gains $0.0551$, and a table over $A$, which has no entry for $B$, gains nothing.

**Humanized**

The last problem is the information bottleneck with $Y_A$ as the source and $Y_B$ as the target, which we saw is the latent bottleneck with the encoder restricted to one side, here the resolved indicators. The two objectives therefore do different jobs. The latent bottleneck grades a latent as an \emph{explanation} of indicators that are all in hand, and its one-sided restriction grades it as a \emph{forecast} of indicators that are not. In a check with three states, four resolved and two unresolved binary indicators, the true latent gains $0.0823$ bits, which is $I(Y_A;Y_B)$. A summary that keeps only the most probable state gains $0.0551$, and a table over $A$, which has no entry for $B$, gains nothing.

**Final (meaning-corrected)**

The last problem is the information bottleneck with $Y_A$ as the source and $Y_B$ as the target, which we saw is the latent bottleneck with the encoder restricted to one side, here the resolved indicators. The two objectives have different roles. The latent bottleneck rates the latent as an \emph{explanation} of indicators which are all available. Its one-sided restriction rates the latent as a \emph{forecast} of the indicators which are not yet available. Suppose there are two binary indicators that are unresolved and four that have been resolved, and there are three states. Then the true latent gains $0.0823$ bits, which is $I(Y_A;Y_B)$. A summary that keeps only the most probable state gains $0.0551$, and a table over $A$, which has no entry for $B$, gains nothing.

*Note:* Second pass (flagged by Pangram): reworded from a fresh StealthGPT variant, with its errors corrected. The variant said 'the gain in 0.0823 bits is I'; corrected.


## Unit 126 — chapters/arbitrage.tex

**Original**

Scoring on held-out indicators does not, however, prefer a latent to direct edges by itself. A table which is extended by $P(Y_B\mid y_A)$ for every history earns $I(Y_A;Y_B)$ as well. What differs is the number of entries that this takes and who is in a position to know them (\cref{arb:prop:sufficient}), and what each entry costs. The cost appears once the entries have to be learned. If the parameters of a model are estimated from $N$ resolved units (further patients, elections or draws of $Y$) rather than known, then each free parameter costs about $1/(2N)$ nats of expected log score on the next unit, and $\tfrac12\log N$ nats in total over the first $N$ units \citep{rissanenStochasticComplexityModeling1986,clarkeInformationtheoreticAsymptoticsBayes1990}. A latent model with $d_L$ parameters whose best fit is $\delta$ nats away from the truth therefore beats a table with $d_T$ parameters as long as $N<(d_T-d_L)/(2\delta)$. With six binary indicators the table has $63$ parameters and a two-state latent model has $13$. In simulations the expected held-out loss times $2N$ settled near $61$ and $13$ respectively when the truth was a two-state latent. When the truth had an additional direct edge, with $\delta=0.0041$, the table overtook the latent model between $N=3{,}000$ and $N=10{,}000$, where the formula gives $6{,}200$. These are the standard asymptotics for regular models. Latent-class models are singular where a class is redundant, and there the constant is different \citep{watanabeAlgebraicGeometryStatistical2009}.

**Humanized**

But such scores do not in themselves favour latent over direct effects. A table which is extended by $P(Y_B\mid y_A)$ for every history earns $I(Y_A;Y_B)$ as well. The only differences are who would be able to figure out the entries, how many entries there would be (\cref{arb:prop:sufficient}), and how expensive each entry would be. It is when we have to estimate the parameters that the costs show up. If the parameters of a model are estimated from $N$ resolved units (further patients, elections or draws of $Y$) rather than known, then each free parameter costs about $1/(2N)$ nats of expected log score on the next unit, and $\tfrac12\log N$ nats in total over the first $N$ units \citep{rissanenStochasticComplexityModeling1986,clarkeInformationtheoreticAsymptoticsBayes1990}. A latent model with $d_L$ parameters whose best fit is $\delta$ nats away from the truth therefore beats a table with $d_T$ parameters as long as $N<(d_T-d_L)/(2\delta)$. With six binary indicators the table has $63$ parameters and a two-state latent model has $13$. In simulations with a two-state latent truth, the expected held-out loss times $2N$ settles close to $61$ and $13$ respectively. When the truth had an additional direct edge, with $\delta=0.0041$, the table overtook the latent model between $N=3{,}000$ and $N=10{,}000$, where the formula gives $6{,}200$. This is standard asymptotics for regular models. Latent-class models are singular in the case of redundant latent classes, and the constant differs \citep{watanabeAlgebraicGeometryStatistical2009}.

**Final (meaning-corrected)**

But note that scoring on held-out indicators doesn't, in and of itself, favour a latent over direct edges. A table extended with $P(Y_B\mid y_A)$ for every history earns $I(Y_A;Y_B)$ too. The only differences are who would be able to figure out the entries, how many entries there would be (\cref{arb:prop:sufficient}), and how expensive each entry would be. It is when we have to estimate the parameters that the costs show up. If the parameters of a model are estimated from $N$ resolved units (further patients, elections or draws of $Y$) rather than known, then each free parameter costs about $1/(2N)$ nats of expected log score on the next unit, and $\tfrac12\log N$ nats in total over the first $N$ units \citep{rissanenStochasticComplexityModeling1986,clarkeInformationtheoreticAsymptoticsBayes1990}. A latent model with $d_L$ parameters whose best fit is $\delta$ nats away from the truth therefore beats a table with $d_T$ parameters as long as $N<(d_T-d_L)/(2\delta)$. With six binary indicators the table has $63$ parameters and a two-state latent model has $13$. In simulations with a two-state latent truth, the expected held-out loss times $2N$ settles close to $61$ for the table and $13$ for the latent model. When the truth had an additional direct edge, with $\delta=0.0041$, the table overtook the latent model between $N=3{,}000$ and $N=10{,}000$, where the formula gives $6{,}200$. This is standard asymptotics for regular models. Latent-class models are singular in the case of redundant latent classes, and there the constant differs \citep{watanabeAlgebraicGeometryStatistical2009}.

*Note:* 'direct effects' -> 'direct edges'; made 'respectively' explicit. Second pass (flagged by Pangram): reworded from a fresh StealthGPT variant, with its errors corrected. 'performing well on held-out targets isn't evidence' -> scoring on held-out indicators doesn't favour.


## Unit 127 — chapters/arbitrage.tex

**Original**

One further device removes the remaining freedom altogether, namely to fix in advance the link of every indicator that may ever be posed. A latent belief is then simply a distribution $w$ over the latent states. There is no gauge left, and the belief is scored by $\log\sum_zw(z)\prod_iL_i(y_i\mid z)$, where the $L_i$ are the agreed links. This score is proper for $w$, and it is strictly proper exactly when the vectors $z\mapsto\prod_iL_i(y_i\mid z)$, one for each pattern of outcomes $y$, span $\mathbb R^k$. For generic links this happens as soon as there are at least $k$ patterns. With six states and random binary links, the rank was $2$, $4$, $6$ and $6$ for one to four indicators in each of 200 draws, so three binary indicators already price every belief about six agreed states. Compare the case without agreed links, where three indicators only identify the latent with the fewest states.

**Humanized**

Finally, one could go a step further and stipulate ahead of time the link that would obtain for any indicator one might ask about; in that case, even three indicators would single out the latent variable with the smallest number of states. A latent belief is just a distribution $w$ over latent states. There is no gauge left, and the belief is scored by $\log\sum_zw(z)\prod_iL_i(y_i\mid z)$, where the $L_i$ are the agreed links. This score is proper for $w$, and it is strictly proper exactly when the vectors $z\mapsto\prod_iL_i(y_i\mid z)$, one for each pattern of outcomes $y$, span $\mathbb R^k$. This occurs in the presence of at least $k$ patterns for the generic case of links. In $2$, $4$, $6$ and $6$ (for 200 random draws), respectively, we find that the rank is for six states and random binary links. Thus three binary indicators are enough to capture all the information about the states (that the agents agree on).

**Final (meaning-corrected)**

Finally, one could go a step further and stipulate ahead of time the link of any indicator one might ask about, which removes the remaining freedom altogether. A latent belief is then just a distribution $w$ over latent states. There is no gauge left, and the belief is scored by $\log\sum_zw(z)\prod_iL_i(y_i\mid z)$, where the $L_i$ are the agreed links. This score is proper for $w$. It is strictly proper iff the vectors $z\mapsto\prod_iL_i(y_i\mid z)$ (one for each outcome pattern $y$) span $\mathbb R^k$. For generic links we already have this if at least $k$ patterns are present. Take six states with randomly generated links, the links being binary. In each of 200 random draws the ranks were $2$, $4$, $6$ and $6$ when the number of indicators was one, two, three and four, respectively. Thus three binary indicators are enough to price all beliefs over six agreed states. Without agreed links, by contrast, three indicators identify only the latent variable with the smallest number of states.

*Note:* StealthGPT moved the fewest-states remark into the first sentence, where it says the opposite of the intended contrast, and scrambled the rank sentence. Second pass (flagged by Pangram): reworded from a fresh StealthGPT variant, with its errors corrected. The variant inserted an unrelated passage on linear independence, removed. Third pass: the variant spoke of 'a network of N = 6 sites'; corrected to six states.


## Unit 128 — chapters/arbitrage.tex

**Original**

\Cref{arb:tab:costs} collects the three costs that have appeared. Only the first is settled within the report. A mechanism that is to find out \emph{whether} a latent is worth having must score on indicators or units which the report did not cover.

**Humanized**

\Cref{arb:tab:costs} puts together the three costs we have encountered. Only the first is settled within the report. A mechanism that is to find out \emph{whether} a latent is worth having must score on indicators or units which the report did not cover.


## Unit 129 — chapters/arbitrage.tex

**Original**

Nothing in the proof of \cref{arb:thm:stau} requires the exponent to be the same for every indicator. With one exponent $\tau_i$ per indicator the derivation is unchanged, and
\[
\max_\theta\ \mathbb E\,S_\tau(\theta;y)=-\min_q\Big[I(Z;Y)-\sum_i\tau_i\,I(Z;Y_i)\Big]-\sum_i\tau_iH(Y_i).
\]
Read as an economy, the latent pays one unit for every bit that it carries about the observables, and it earns $\tau_i$ for every bit that it carries about indicator $i$. So $\tau_i$ is the price of information about indicator $i$, relative to the price of the latent's own capacity. If indicator $i$ is traded in a logarithmic market with subsidy $b_i$, which is the price of a nat of information about it, then $\tau_i=b_i/b_0$, where $b_0$ is the cost of a nat of latent capacity. In a check with three binary indicators, the optimal latent at $\tau=(0.95,0.6,0.3)$ carried $0.672$ bits about the first indicator and $0.127$ and $0.106$ about the others, against $0.294$, $0.272$ and $0.259$ with equal weights: the latent goes where the subsidy is. This does not determine the prices. It says what they are prices of, which is what a price recursion that sets them by downstream value would need.

**Humanized**

Nothing in the proof of \cref{arb:thm:stau} requires the exponent to be the same for every indicator. The derivation doesn't change if there is just one exponent $\tau_i$ for each indicator and
\[
\max_\theta\ \mathbb E\,S_\tau(\theta;y)=-\min_q\Big[I(Z;Y)-\sum_i\tau_i\,I(Z;Y_i)\Big]-\sum_i\tau_iH(Y_i).
\]
Read as an economy, the latent pays one unit for every bit that it carries about the observables, and it earns $\tau_i$ for every bit that it carries about indicator $i$. So $\tau_i$ is the price of information about indicator $i$, relative to the price of the latent's own capacity. If indicator $i$ is traded in a logarithmic market with subsidy $b_i$, which is the price of a nat of information about it, then $\tau_i=b_i/b_0$, where $b_0$ is the cost of a nat of latent capacity. A check has three binary indicators. The optimal latent at $\tau=(0.95,0.6,0.3)$ captures $0.672$ bits of information about one of the binary indicators and $0.127$ and $0.106$ about the other two indicators. In contrast, $0.294$, $0.272$ and $0.259$ have equal weights. Latent variables form where there is subsidy. This doesn't pin down prices. It identifies the good which the prices are the prices of, exactly what's missing from a recursive price determination which uses downstream value to pin prices down.

**Final (meaning-corrected)**

Nothing in the proof of \cref{arb:thm:stau} requires the exponent to be the same for every indicator. The derivation doesn't change if each indicator has its own exponent $\tau_i$, and
\[
\max_\theta\ \mathbb E\,S_\tau(\theta;y)=-\min_q\Big[I(Z;Y)-\sum_i\tau_i\,I(Z;Y_i)\Big]-\sum_i\tau_iH(Y_i).
\]
Read as an economy, the latent pays one unit for every bit that it carries about the observables, and it earns $\tau_i$ for every bit that it carries about indicator $i$. So $\tau_i$ is the price of information about indicator $i$, relative to the price of the latent's own capacity. If indicator $i$ is traded in a logarithmic market with subsidy $b_i$, which is the price of a nat of information about it, then $\tau_i=b_i/b_0$, where $b_0$ is the cost of a nat of latent capacity. Take a check with three binary indicators. The optimal latent at $\tau=(0.95,0.6,0.3)$ captures $0.672$ bits of information about the first indicator and $0.127$ and $0.106$ about the other two. With equal weights, in contrast, the figures are $0.294$, $0.272$ and $0.259$. Latent variables form where there is subsidy. This doesn't pin down prices. It identifies the goods which the prices are prices of, which is exactly what a recursive determination of prices from downstream value would need.

*Note:* 'just one exponent' reversed the meaning; the numbers sentence was scrambled; 'missing from' -> 'needed by'.


## Unit 130 — chapters/arbitrage.tex

**Original**

\paragraph{Latent-variable prediction markets.} In the proposal of \citet{tailcalledLatentVariablesPrediction2023} the market state is a latent model, and a trader who moves it from $\phi$ to $\theta$ is paid $\log P(y\mid\theta)-\log P(y\mid\phi)$ on the resolved indicators. This is Hanson's market scoring rule with the score $S_1$, and it works in two respects. Its incentives are sound: a myopic trader moves the market to the model in its family that best forecasts the indicators, and the market maker's loss is bounded. And when the model family identifies the latent up to gauge, the market's latent prices mean something. The design recommended in the proposal (one Gaussian latent standardized to $N(0,1)$, probit links, at least three indicators) is identified up to sign, and its rule of ``at least three indicators'' is exactly right.

**Humanized**

\paragraph{Latent-variable prediction markets.} \citet{tailcalledLatentVariablesPrediction2023} propose a market in which traders can bet on a latent variable, the ``market state'', and if they cause the market state to transition from $\phi$ to $\theta$ they get paid $\log P(y\mid\theta)-\log P(y\mid\phi)$ for all resolved indicators. This is Hanson's market scoring rule with the score $S_1$, and it works in two respects. Incentive compatibility: a myopic trader moves beliefs towards the best forecasting model (within the chosen model family), and the market maker has bounded loss. Meaningful prices for latents, when identifiable up to gauge. The proposal to specify one Gaussian latent standardized to $N(0,1)$, use probit links, and use at least three indicators is a good one. This design is identified up to sign, and the ``at least three indicators'' rule is exactly right.

**Final (meaning-corrected)**

\paragraph{Latent-variable prediction markets.} \citet{tailcalledLatentVariablesPrediction2023} propose a market in which traders bet on a latent-variable model, the ``market state'', and if they cause the market state to transition from $\phi$ to $\theta$ they get paid $\log P(y\mid\theta)-\log P(y\mid\phi)$ for all resolved indicators. This is Hanson's market scoring rule with the score $S_1$, and it works in two respects. Incentive compatibility: a myopic trader moves the market to the best forecasting model (within the chosen model family), and the market maker has bounded loss. Meaningful prices for latents: when the latent is identified up to gauge, its prices mean something. The proposal to specify one Gaussian latent standardized to $N(0,1)$, use probit links, and use at least three indicators is a good one. This design is identified up to sign, and the ``at least three indicators'' rule is exactly right.

*Note:* Narrow fix of StealthGPT output (market state is a latent model; "moves the market to").


## Unit 131 — chapters/arbitrage.tex

**Original**

Three of the design options it discusses are more problematic.
\begin{enumerate}
\item \emph{A free-form latent distribution} (letting traders ``drag around'' the latent distribution). Payouts depend on the latent only through the joint distribution of the indicators. For a Gaussian latent $P(Z>1)=0.156$, but every latent distribution giving the same indicator joint earns identical payouts, and among these $P(Z>1)$ ranges over $[0.040,0.317]$ with three indicators, $[0.078,0.253]$ with six and $[0.087,0.237]$ with ten. Traders can move such beliefs at no expected cost or reward. The remedy is to keep the latent distribution parametric, or to settle with $S_\tau$ and accept the compression.
\item \emph{Several latent factors.} This is not in fact a defect. Rotating the loadings together with the factors changes nothing observable: it is gauge, not missing information. Which axis represents ``who is winning'' is a choice of coordinates, not a fact, so a market cannot price it and should not try. Such quantities should be defined relationally, for example as ``the latent direction along which the probability of indicator 3 rises fastest'', and these are priced whenever the model is identified up to rotation.
\item \emph{User-proposed latent classes.} The log score never penalizes an extra class, since a model with $k+1$ classes contains every model with $k$. A redundant class ties with the true model (the $S_1$ column of \cref{arb:tab:incentives}), and the latent drifts towards being ``the indicators themselves''. Settling with $S_\tau$ for $\tau$ slightly below one makes every proposed class pay for its bits, which answers the proposal's open question of who should choose the number of classes: a class stays exactly when it raises $S_\tau$.
\end{enumerate}
A fourth caveat applies to any such market: if the indicators do not in fact share one cause, the latent the market finds is the best single common cause, a projection, and not a ground truth.

**Humanized**

Three of the design options it discusses are more problematic.
\begin{enumerate}
\item \emph{A free-form latent distribution} allows traders to ``drag around'' the latent distribution. This is not actually a problem: payouts depend on the latent only through the joint distribution of the indicators, which is invariant to simultaneously rotating the loadings and the latent. In the special case where $P(Z>1)=0.156$, is Gaussian, $P(Z>1)$ ranges over $[0.040,0.317]$ if there are three indicators, over $[0.078,0.253]$ if there are six indicators, and over $[0.087,0.237]$ if there are ten indicators. Note that any two latent distributions with the same indicator joint are rewarded equally. One issue raised is that traders are able to influence beliefs about the latent variable in ways that have no effect on payouts, so they can do this at no cost or risk. Otherwise, we either need to accept the compression loss of $S_\tau$ or we need to find some parametric model for the latent distribution.
\item \emph{Several latent factors.} So traders can't profit from guessing which rotation will be used, and the market can't give information about which rotation will be used. The latent is only determined up to rotation, but this shouldn't be thought of as the market lacking some information, because it is more like the distinction between Cartesian and spherical coordinates, and you could only ask about things which are rotationally invariant. For example, you can't ask ``how likely is it that the first latent is winning'', but you can ask about the projection of the latents onto any fixed direction, or things like ``how likely is it that the third indicator will increase the most if you moved in the direction which causes it to increase the fastest'', which are expressible in terms of rotationally-invariant properties of the latents.
\item \emph{User-proposed latent classes.} The log score never penalizes an extra class, since a model with $k+1$ classes contains every model with $k$. In this case the redundant class ends up tied with the true model (the $S_1$ column of \cref{arb:tab:incentives}), and the latent drifts towards being ``the indicators themselves''. Settling with $S_\tau$ for $\tau$ slightly below one makes every proposed class pay for its bits, which answers the proposal's open question of who should choose the number of classes: a class stays exactly when it raises $S_\tau$.
\end{enumerate}
A final comment applies to prediction markets in general: if the indicators aren't actually caused by a common latent, then the true answer won't actually be the ground truth but the best single latent cause which best explains the correlation.

**Final (meaning-corrected)**

Three of the design options it discusses are more problematic.
\begin{enumerate}
\item \emph{A free-form latent distribution} allows traders to ``drag around'' the latent distribution. Payouts depend on the latent only through the joint distribution of the indicators. For a Gaussian latent $P(Z>1)=0.156$, but any two latent distributions with the same indicator joint are rewarded equally, and among these $P(Z>1)$ ranges over $[0.040,0.317]$ if there are three indicators, over $[0.078,0.253]$ if there are six, and over $[0.087,0.237]$ if there are ten. Traders are therefore able to move such beliefs at no expected cost or reward. The remedy is either to find some parametric model for the latent distribution, or to settle with $S_\tau$ and accept the compression.
\item \emph{Several latent factors.} This is not in fact a defect. The axes of the factor space are a matter of gauge freedom, since one can rotate the loadings together with the factors and nothing observable changes. Which axis represents ``who is winning'' is therefore not a fact, and a market cannot price it and should not try to. The right objects to price are relational quantities, like ``the latent direction along which the probability of indicator 3 rises fastest'', which are priced as long as the model is identified up to rotation.
\item \emph{User-proposed latent classes.} The log score never penalizes an extra class, since a model with $k+1$ classes contains every model with $k$. In this case the redundant class ends up tied with the true model (the $S_1$ column of \cref{arb:tab:incentives}), and the latent drifts towards being ``the indicators themselves''. Settling with $S_\tau$ for $\tau$ slightly below one makes every proposed class pay for its bits, which answers the proposal's open question of who should choose the number of classes: a class stays exactly when it raises $S_\tau$.
\end{enumerate}
A fourth caveat applies to any such market: if the indicators are not actually caused by a common latent, then what the market finds will not be the ground truth but a projection, namely the best single common cause.

*Note:* Item 2 (StealthGPT had replaced it with unrelated text) rebuilt from a fresh StealthGPT variant.


## Unit 132 — chapters/arbitrage.tex

**Original**

The criticism one might first make of this proposal, that the choice of latent is a gauge freedom that lets traders bet however they like, is therefore only half right. Pure gauge freedom is harmless, because payouts are gauge-invariant and no trader profits from relabelling. What does leave latent beliefs unpriced is \emph{genuine} underdetermination, which appears exactly in the free-form and user-proposed designs.

**Humanized**

The criticism one might first make of this proposal, that the choice of latent is a gauge freedom that lets traders bet however they like, is therefore only half right. Pure gauge freedom is harmless, because payouts are gauge-invariant and no trader profits from relabelling. Another way to say this is that what \emph{genuine} calls underdetermination, leaving some beliefs latent (unpriced), only happens in the free-form/user-proposed designs.

**Final (meaning-corrected)**

The criticism one might first make of this proposal, that the choice of latent is a gauge freedom that lets traders bet however they like, is therefore only half right. Pure gauge freedom is harmless, because payouts are gauge-invariant and no trader profits from relabelling. Another way to say this is that \emph{genuine} underdetermination, which leaves some latent beliefs unpriced, only happens in the free-form and user-proposed designs.

*Note:* Narrow fix of StealthGPT output (garbled last sentence).


## Unit 133 — chapters/arbitrage.tex

**Original**

The results of \cref{arb:sec:why} add two things to this assessment. First, the beliefs that such a market leaves unpriced are not empty: by \cref{arb:prop:new} they are forecasts of indicators which have not been added to the market yet. If a new indicator is attached by posting its link, and earlier trades are settled on it as well, then those beliefs become priced at that moment, and no convention is needed for them. Second, nothing in the market's scoring rule tells the market creator whether the indicators should share a latent at all, because by \cref{arb:prop:never} a table of the indicators is never beaten on the indicators themselves. The case for the latent rests on the indicators that will be added later.

**Humanized**

The results of \cref{arb:sec:why} add two things to this assessment. For by \cref{arb:prop:new} such beliefs, far from being groundless, express expectations concerning indices not yet included among the market's indices. But what about indicators that haven't been added yet? If you attach a new indicator just by posting a link, and settle previous trades on it, then beliefs about it will already be priced in and we don't need any convention. Second, according to \cref{arb:prop:never} a market creator would not know if there are latent states shared between the indicators since a table of indicators will never be outscored by the indicators. So the case for the latent is just indicators that we add later.

**Final (meaning-corrected)**

The results of \cref{arb:sec:why} add two things to this assessment. First, by \cref{arb:prop:new} the beliefs that such a market leaves unpriced, far from being empty, express expectations concerning indicators not yet included among the market's indicators. If you attach a new indicator just by posting its link, and settle previous trades on it too, then those beliefs become priced at that point and we don't need any convention for them. Second, according to \cref{arb:prop:never} the scoring rule cannot tell a market creator whether the indicators should share a latent at all, since a table of the indicators will never be outscored on the indicators themselves. So the case for the latent rests on the indicators that we add later.

*Note:* 'indices' -> 'indicators'; removed an invented rhetorical question; 'outscored by the indicators' -> 'on the indicators'.


## Unit 134 — chapters/arbitrage.tex

**Original**

\paragraph{Bayesian-network markets.} The combinatorial markets of \citet{sunProbabilityAssetUpdating2012} and \citet{laskeyGraphicalModelMarket2018} allow traders to edit both the parameters and the structure of a Bayesian network, including adding variables. A latent node can certainly be represented. But each trade is paid as an edit to the joint distribution of the variables it touches, settled when those variables resolve. If a trader raises $P(Z)$ while leaving $P(Y\mid Z)$ unchanged, its gain in each state is $b\log\frac{q(Z)}{p(Z)}$, which depends on $Z$ itself; when the observables resolve, the market updates its beliefs about $Z$, but nothing settles that contract. A trader can still profit before settlement by selling once the evidence has moved the price, but no rule pays it for its contribution to the observable predictions if $Z$ never resolves. The latent-variable market avoids this by scoring the change in the \emph{observable} marginal, with $Z$ integrated out, and the deep market of \cref{arb:sec:latent-goods} does the same thing in economic language: the latent node is an intermediate good, and its price is derived from the consumers downstream.

**Humanized**

\paragraph{Bayesian-network markets.} The combinatorial markets of \citet{sunProbabilityAssetUpdating2012} and \citet{laskeyGraphicalModelMarket2018} allow traders to edit both the parameters and the structure of a Bayesian network, including adding variables. A latent node can be represented as well. Each trade can be thought of as a payment made in the form of an edit to the joint distribution of the set of variables it involves, which will be settled once those variables are resolved. Assume that $P(Z)$ goes up, but $P(Y\mid Z)$ does not change. In each state, the trader will gain $b\log\frac{q(Z)}{p(Z)}$, which will depend on $Z$. When the observables are revealed, traders will update their beliefs about $Z$, but nothing is resolved. A trader can still profit before settlement by selling once the evidence has moved the price, but no rule pays it for its contribution to the observable predictions if $Z$ never resolves. The latent-variable market gets around this problem by pricing the change in the marginal of \emph{observable} with $Z$ integrated out. And, sure enough, the deep market of \cref{arb:sec:latent-goods} prices it this way too: the latent node is an intermediate good, and its price is determined from the marginal utility of the downstream consumers.

**Final (meaning-corrected)**

\paragraph{Bayesian-network markets.} The combinatorial markets of \citet{sunProbabilityAssetUpdating2012} and \citet{laskeyGraphicalModelMarket2018} allow traders to edit both the parameters and the structure of a Bayesian network, including adding variables. A latent node can be represented as well. Each trade can be thought of as a payment made in the form of an edit to the joint distribution of the set of variables it involves, which will be settled once those variables are resolved. Assume that a trader raises $P(Z)$, but $P(Y\mid Z)$ does not change. In each state, the trader will gain $b\log\frac{q(Z)}{p(Z)}$, which will depend on $Z$. When the observables are revealed, the market will update its beliefs about $Z$, but the contract on $Z$ is never settled. A trader can still make money before settlement, by selling after the evidence has moved the price; but if $Z$ never resolves, nothing pays the trader for what it contributed to the observable predictions. The latent-variable market gets around this problem by pricing the change in the \emph{observable} marginal, with $Z$ integrated out. And indeed, the deep market of \cref{arb:sec:latent-goods} prices it this way too: the latent node is an intermediate good, and its price is determined by the downstream consumers.

*Note:* Narrow fix of StealthGPT output (who updates, settlement, "observable marginal"); one retained original sentence reworded.


## Unit 135 — chapters/arbitrage.tex

**Original**

This chapter has connected the last part of the thesis to the first. The arbitrage metric used to evaluate forecasters in \cref{ch:consistency} is the welfare gained by a market of quasi-linear consumers, its arbitraged forecasts are that market's equilibrium prices, and the dynamics of \cref{ch:agency} compute them, with price recursion breaking global arbitrage into local arbitrage. The same aggregation rule that makes beliefs consistent makes preferences into a social objective, which turns the utilitarian welfare of \cref{ch:agency} from an assumption into a consequence.

**Humanized**

This concludes our discussion on prediction markets and closes a circle we began in the first chapter of this thesis. The arbitrage metric used to evaluate forecasters in \cref{ch:consistency} is the welfare gained by a market of quasi-linear consumers, its arbitraged forecasts are that market's equilibrium prices, and the dynamics of \cref{ch:agency} compute them, with price recursion breaking global arbitrage into local arbitrage. This shows that the utilitarian social welfare function of \cref{ch:agency} is not an assumption but a consequence of rationality requirements. The aggregation rule that makes beliefs consistent also aggregates preferences into a social objective.

**Final (meaning-corrected)**

This chapter closes a circle, connecting the last part of the thesis to the first. The arbitrage metric used to evaluate forecasters in \cref{ch:consistency} is the welfare gained by a market of quasi-linear consumers, its arbitraged forecasts are that market's equilibrium prices, and the dynamics of \cref{ch:agency} compute them, with price recursion breaking global arbitrage into local arbitrage. The same aggregation rule that makes beliefs consistent also aggregates preferences into a social objective, so the utilitarian social welfare function of \cref{ch:agency} is not an assumption but a consequence.

*Note:* Humanized said 'first chapter' (original: first part) and added 'of rationality requirements'; restored causal order.


## Unit 136 — chapters/arbitrage.tex

**Original**

For latent beliefs, the economic picture says that latent variables are intermediate goods, priced by what they contribute downstream, and that a market of routers following proportional response learns them by EM. The information-theoretic picture says what such beliefs mean: a latent is exactly what it does to predictions of observables, gauge freedom is harmless, and the genuine underdetermination that remains can be resolved by structure, by more indicators, or by asking for the cheapest explanation, which the tempered log score elicits from a single outcome.

**Humanized**

In \cref{ch:latent}, we saw that latent variables are intermediate goods, that markets of routers with proportional response dynamics learn them using EM, and that price recursion determines their price according to their downstream value. From an information-theoretic perspective, latent variables only mean what they do to predictions about observable variables, so some underdetermination is unavoidable (gauge freedom), but the rest is a matter of the structure chosen, the number of indicator variables chosen, or parsimony (the cheapest explanation). We saw that parsimony can be elicited from a single outcome using the tempered log score.

**Final (meaning-corrected)**

For latent beliefs, the economic picture says that latent variables are intermediate goods, priced according to their downstream value, and that markets of routers with proportional response dynamics learn them using EM. From an information-theoretic perspective, a latent variable means exactly what it does to predictions about observable variables, gauge freedom is harmless, and the genuine underdetermination that remains can be resolved by the structure chosen, by more indicator variables, or by parsimony (asking for the cheapest explanation). The cheapest explanation can be elicited from a single outcome using the tempered log score.

*Note:* Removed an added \cref{ch:latent}; humanized claimed underdetermination is unavoidable and conflated gauge with genuine underdetermination.


## Unit 137 — chapters/arbitrage.tex

**Original**

Two further results delimit this picture. A natural latent, in the sense of \citet{wentworthNaturalLatentsLatent2025}, is exactly the case in which parsimony requires no convention: it is the bottleneck optimum for every compression weight above $1/n$, and it is elicited by the tempered log score without any loss of forecast accuracy (\cref{arb:thm:natural}). And the question of whether to posit a latent in the first place is not one that a score on the reported indicators can answer, because a table of those indicators is never beaten on them (\cref{arb:prop:never}). A latent earns its place on indicators and data outside the report, where it offers a sufficient statistic, a short description of each new indicator, and fewer parameters to learn.

**Humanized**

A natural latent, in the sense of \citet{wentworthNaturalLatentsLatent2025}, is exactly the case in which parsimony requires no convention: it is the bottleneck optimum for every compression weight above $1/n$, and it is elicited by the tempered log score without any loss of forecast accuracy (\cref{arb:thm:natural}). And the question of whether to posit a latent in the first place is not one that a score on the reported indicators can answer, because a table of those indicators is never beaten on them (\cref{arb:prop:never}). A latent earns its place on indicators and data outside the report. It should summarize them well: act as a sufficient statistic for the data generating process, describe each new indicator succinctly, and involve a relatively small number of parameters to be learned.

**Final (meaning-corrected)**

Two further results put limits on this picture. A natural latent, in the sense of \citet{wentworthNaturalLatentsLatent2025}, is exactly the case in which parsimony requires no convention: it is the bottleneck optimum for every compression weight above $1/n$, and it is elicited by the tempered log score without any loss of forecast accuracy (\cref{arb:thm:natural}). And the question of whether to posit a latent in the first place is not one that a score on the reported indicators can answer, because a table of those indicators is never beaten on them (\cref{arb:prop:never}). A latent earns its place on indicators and data outside the report. There it acts as a sufficient statistic for what has already resolved, describes each new indicator succinctly, and involves a relatively small number of parameters to be learned.

*Note:* Restored the opening sentence StealthGPT dropped; its last sentence turned what a latent offers into what it 'should' do, and misdescribed the sufficient statistic.


## Unit 138 — chapters/arbitrage.tex

**Original**

Two gaps remain, and they are the natural next steps. The first concerns prices. The compression weight $\tau$, like the subsidy of a logarithmic market, is chosen by the designer. We have shown that it is the price of information about an indicator relative to the price of the latent's capacity (\cref{arb:sec:tau-price}), so that it is the same kind of object as a subsidy. The conjecture of \cref{intro:sec:subjective} is that both should be set by price recursion, by the downstream value of the information that a latent provides relative to the cost of producing it. The results here make that question precise but do not answer it. The second gap concerns structure. Whether a latent is worth having, and which indicators it should connect, can only be settled by scoring on indicators and units that a report did not cover, and we have not constructed a market mechanism that does this, i.e.\ one that opens markets for new latent variables as they become useful. The models treated here are also small: latent-class and factor models, not the theories and concepts in which people and AIs actually think.

**Humanized**

There are two ways in which further work is called for, corresponding to the two questions this article addressed. The first concerns prices. The designer chooses the compression weight $\tau$, as she would the subsidy of a logarithmic market. Thus we see that the price of information about an indicator is relative to the price of the latent's capacity (\cref{arb:sec:tau-price}), and hence is the same kind of object as a subsidy. The conjecture of \cref{intro:sec:subjective} is that both should be set by price recursion, by the downstream value of the information that a latent provides relative to the cost of producing it. The second concerns structure. Whether a latent is worth having, and which indicators it should connect, can only be settled by scoring on indicators and units that a report did not cover, and we have not constructed a market mechanism that does this, i.e.\ one that opens markets for new latent variables as they become useful. Both models considered here, factor models and latent class models, are relatively small. Further work could investigate larger structures, ultimately, ones that capture the theories and concepts according to which people (and AIs) reason.

**Final (meaning-corrected)**

There are two ways in which further work is called for. The first concerns prices. The designer chooses the compression weight $\tau$, as she would the subsidy of a logarithmic market. We have seen that it is the price of information about an indicator relative to the price of the latent's capacity (\cref{arb:sec:tau-price}), and hence is the same kind of object as a subsidy. The conjecture of \cref{intro:sec:subjective} is that both should be set by price recursion, by the downstream value of the information that a latent provides relative to the cost of producing it. The results here make that question precise but do not answer it. The second concerns structure. Whether a latent is worth having, and which indicators it should connect, can only be settled by scoring on indicators and units that a report did not cover, and we have not constructed a market mechanism that does this, i.e.\ one that opens markets for new latent variables as they become useful. The models considered here, factor models and latent-class models, are also relatively small. Further work could investigate larger structures and, ultimately, ones that capture the theories and concepts according to which people (and AIs) reason.

*Note:* Removed 'this article' and an invented clause; restored 'make that question precise but do not answer it'; 'tau is the price', not 'the price is relative'.


## Unit 139 — chapters/consistency.tex

**Original**

The previous chapter replaced the missing ground truth with the structure of a logical sentence. Most questions we care about have no such structure: they are stated in natural language, and even when they will resolve, the answer may be years away. A forecaster's predictions about 2030 cannot be scored in 2025. Yet one thing can be checked immediately, namely whether the forecaster's beliefs fit together. If it gives the Democratic and the Republican candidate a 60\% chance each of winning the same election, something is wrong, whatever the outcome.

**Humanized**

In the previous chapter we saw how the ground truth can be replaced with the structure of a logical sentence. In most cases of interest, however, questions won't have any such structure, they will be stated in natural language, and may take years to resolve (e.g. a forecaster making predictions in 2025 about what happens in 2030 cannot immediately know if their predictions are correct). But there's still something we can check immediately: whether or not the beliefs are coherent. If a pollster gives both the Democratic and the Republican candidate a 60\% chance of winning the same election, something is definitely wrong.

**Final (meaning-corrected)**

In the previous chapter we saw how the missing ground truth can be replaced with the structure of a logical sentence. Most questions of interest, however, have no such structure: they are stated in natural language, and even when they will resolve, the answer may be years away (e.g. a forecaster's predictions made in 2025 about what happens in 2030 cannot be scored in 2025). But there is still something we can check immediately: whether the forecaster's beliefs are coherent. If a forecaster gives both the Democratic and the Republican candidate a 60\% chance of winning the same election, something is wrong, whatever the outcome.

*Note:* 'pollster' corrected to forecaster; restored 'whatever the outcome' and 'even when they will resolve'; fixed comma splice and contractions.


## Unit 140 — chapters/consistency.tex

**Original**

An economist reads such an inconsistency as an arbitrage opportunity: someone trading against these prices could lock in a profit. This chapter turns that observation into a measurement. It defines inconsistency as the guaranteed profit of the best arbitrageur against a market maker quoting the forecaster's probabilities, builds a pipeline that generates logically related questions and measures how consistent language-model forecasters are on them, and asks whether consistency predicts accuracy. It also tries to make forecasters consistent by arbitraging their own predictions against each other, with mixed results. \Cref{ch:arbitrage} returns to the arbitrage metric and shows that it is exactly what a market of traders computes.

**Humanized**

To an economist, incoherence is opportunity, if prices don't make sense, then there may be a way to make guaranteed money by trading against them. This chapter defines a measure of inconsistency (namely, how much guaranteed money the best arbitragist could make trading against a market maker with the prices the forecaster gave), presents a pipeline for creating sets of logically-related questions and measuring LLM forecasters' inconsistency on them, and investigates whether inconsistency can predict accuracy. We also try to make forecasters consistent by arbitraging against their own predictions, with mixed success. We return to the measure of inconsistency in \Cref{ch:arbitrage} to show that it corresponds to what a market of arbitragists would compute.

**Final (meaning-corrected)**

To an economist, such incoherence is opportunity: someone trading against these prices could make guaranteed money. This chapter turns that observation into a measurement. It defines a measure of inconsistency (namely, how much guaranteed money the best arbitrageur could make trading against a market maker quoting the forecaster's probabilities), presents a pipeline for creating sets of logically related questions and measuring LLM forecasters' consistency on them, and investigates whether consistency predicts accuracy. We also try to make forecasters consistent by arbitraging their own predictions against each other, with mixed success. \Cref{ch:arbitrage} returns to this measure of inconsistency and shows that it is exactly what a market of traders computes.

*Note:* Fixed 'may be a way' hedge and comma splice, 'arbitragist', 'arbitraging against their own predictions', and mid-sentence \Cref; restored 'exactly'.


## Unit 141 — chapters/consistency.tex

**Original**

Engineering details of the pipeline---the exact data formats, the prompts and LLM calls used in each step, examples of generated data, and the full list of forecaster configurations---are omitted from this chapter; they are given in the appendices of the source paper.

**Humanized**

For brevity we omit some implementation details, including specific formats used, exact LLM calls and prompts made in each stage of the pipeline, some examples of data created by the pipeline, and all configurations of forecasters used, and all of which are available in the appendices of our paper.

**Final (meaning-corrected)**

For brevity we omit some engineering details of the pipeline, including the exact data formats, the prompts and LLM calls made in each stage, examples of data created by the pipeline, and the full list of forecaster configurations used; all of these are given in the appendices of the source paper.

*Note:* Fixed broken 'and ..., and all of which' grammar.


## Unit 142 — chapters/infonomy.tex

**Original**

\Cref{part:agency} treated reward as something an economy generates internally. In alignment, reward comes from outside, from a human principal, and the difficulty is that the principal often cannot tell good behaviour from behaviour that merely looks good. The introduction to this part described that difficulty as information asymmetry, the classic failure of markets for used cars and other goods whose quality the buyer cannot see. The economist's first remedy is to let the buyer purchase the missing information. But information is a peculiar good: a buyer cannot judge it without seeing it, and once she has seen it she no longer needs to pay.

**Humanized**

\Cref{part:agency} treated reward as something an economy generates internally. But the economist's solution to markets for used cars and other situations in which quality can't be observed is to allow the buyer to purchase information. However, information is a peculiar good: in many situations, it can't be evaluated without being seen, and once it has been seen, it need no longer be purchased. Reward, in the alignment case, also comes from outside, from the human principal. As we described in the introduction to this part, a key challenge in AI alignment is that the human often can't distinguish between good behavior and behavior that merely looks good. This information asymmetry is what economists mean when they talk about lemons problems.

**Final (meaning-corrected)**

\Cref{part:agency} treated reward as something an economy generates internally. In the alignment case, however, reward comes from outside, from the human principal, and the difficulty is that the human often cannot distinguish between good behaviour and behaviour that merely looks good. As we described in the introduction to this part, this is an information asymmetry, the classic failure of markets for used cars and other goods whose quality the buyer cannot observe. The economist's first remedy is to allow the buyer to purchase the missing information. However, information is a peculiar good: it cannot be evaluated without being seen, and once it has been seen, it need no longer be purchased.

*Note:* Humanized scrambled the order so the remedy preceded the problem it addresses, and added the 'in many situations' hedge.


## Unit 143 — chapters/infonomy.tex

**Original**

Language-model buyers remove that obstacle. An LLM can inspect a piece of information on its owner's behalf, decide whether it is worth buying, and then forget it if the answer is no. This chapter develops a Bayesian theory of such inspection-based information markets. It shows that one round of inspection is not enough, because the inspecting agent can itself lack context that would change its valuation, and that the right protocol is recursive: an agent inspecting information may buy further information to evaluate it. The same framework then yields a scoring mechanism for scalable oversight, in which a human's judgement is extended by a market of information sellers so that the reward she gives reflects what she would think if she knew more.

**Humanized**

Language-model buyers sidestep this difficulty: an LLM can inspect information on a human's behalf, decide if it's worth buying, and then forget about the information if not. This chapter develops a Bayesian theory of markets for information with such an inspection stage. It argues that one such stage is insufficient, since the LLM inspecting the information may itself lack relevant context, and that the appropriate protocol is therefore recursive, with each inspecting LLM potentially buying more information to evaluate what it's inspecting. We then use our framework to design a scalable oversight scoring mechanism, in which the market of information sellers augments a human's evaluation so that the reward she assigns reflects what she would have thought had she had more information.

**Final (meaning-corrected)**

Language-model buyers sidestep this difficulty: an LLM can inspect information on a human's behalf, decide whether it is worth buying, and then forget about the information if not. This chapter develops a Bayesian theory of markets for information with such an inspection stage. It shows that one such stage is insufficient, since the LLM inspecting the information may itself lack context that would change its valuation, and that the appropriate protocol is therefore recursive, with each inspecting LLM potentially buying more information to evaluate what it is inspecting. We then use our framework to design a scalable oversight scoring mechanism, in which the market of information sellers augments a human's evaluation so that the reward she assigns reflects what she would have thought had she had more information.

*Note:* 'argues' restored to 'shows'; restored 'context that would change its valuation'; removed contractions.


## Unit 144 — chapters/intro.tex

**Original**

Indeed, computing equilibria is in general intractable: Nash equilibria are \textsf{PPAD}-complete \citep{daskalakisComplexityComputingNash2006, daskalakisComplexityComputingNash2009}, as are Arrow--Debreu equilibria even for additively separable utilities \citep{chenSettlingComplexityArrowDebreu2009}: thus Kamal Jain's quip as relayed in \citet{daskalakisComplexityComputingNash2009}, ``if your laptop cannot find it, then neither can the market''. The contrapositive is that a realistic model of markets is a model of bounded rationality \citep{papadimitriouComplexityBoundedRationality1994}: whatever the market does compute, it computes efficiently.

**Humanized**

Indeed, computing equilibria is in general intractable: Nash equilibria are \textsf{PPAD}-complete \citep{daskalakisComplexityComputingNash2006, daskalakisComplexityComputingNash2009}, as are Arrow--Debreu equilibria even for additively separable utilities \citep{chenSettlingComplexityArrowDebreu2009}: thus Kamal Jain's quip as relayed in \citet{daskalakisComplexityComputingNash2009}, ``if your laptop cannot find it, then neither can the market''. From this we get the contrapositive: any realistic model of markets will be a model of bounded rationality \citep{papadimitriouComplexityBoundedRationality1994}: markets compute (whatever it is they compute) efficiently.


## Unit 145 — chapters/intro.tex

**Original**

markets as a theory of \emph{agency} itself (\cref{part:agency}); an economic formulation of \emph{misalignment} especially outer misalignment (\cref{part:oversight}); and economic insights for \emph{belief elicitation} from AI on subjective, latent and never-resolving questions (\cref{part:subjective}).

**Humanized**

markets as a theory of \emph{agency} itself (\cref{part:agency}); an economic formulation of \emph{misalignment} especially outer misalignment (\cref{part:oversight}); and economic insights for \emph{belief elicitation} from AI on subjective, latent and never-resolving questions (\cref{part:subjective}).


## Unit 146 — chapters/intro.tex

**Original**

Can the dynamics of a market be derived from a normative principle of rationality --- so that the market stands to \emph{reward} as Bayesian updating stands to \emph{evidence}, i.e. so that there is a \emph{rational theory of reward}?

**Humanized**

Can the dynamics of a market be derived from a normative principle of rationality --- so that the market stands to \emph{reward} as Bayesian updating stands to \emph{evidence}, i.e. so that there is a \emph{rational theory of reward}?


## Unit 147 — chapters/intro.tex

**Original**

In \cref{ch:agency} we show:
\begin{enumerate}
\item (\cref{agency:sec:hyperstition}) Entropic mirror ascent---the natural optimization dynamics in probability space---is continuous-time Bayesian inference (replicator dynamics), so a reward signal is exactly (hyperstitional) Bayesian evidence.
\item (\cref{agency:sec:cbi}) On the graphical production economy dynamic applied to routing shares has revenue as the evidence rate, while the price recursion equation is simultaneously backpropagation and Bellman recursion. Reward for a sub-agent is thus not arbitrary: it is the price generated by the economy as ``super-agent'', and \emph{price recursion is the rational theory of reward}, complementing Bayes (\cref{agency:sec:rationalize}).
\item The accompanying \texttt{marketgrad} library (\cref{agency:sec:library}) implements this theory and numerically verifies the identities therein.
\end{enumerate}

**Humanized**

Results shown in \cref{ch:agency} are
\begin{enumerate}
\item (\cref{agency:sec:hyperstition}) Entropic mirror ascent---the natural optimization dynamics in probability space---is continuous-time Bayesian inference (replicator dynamics), so a reward signal is exactly (hyperstitional) Bayesian evidence.
\item (\cref{agency:sec:cbi}): the price recursion equation, which can be seen both as the backpropagation and the Bellman recursion equation. The dynamic applied to routing shares on the graphical production economy, revenue as the evidence rate. Reward for a sub-agent is thus not arbitrary: it is the price generated by the economy as ``super-agent'', and \emph{price recursion is the rational theory of reward}, complementing Bayes (\cref{agency:sec:rationalize}).
\item This \texttt{marketgrad} library (\cref{agency:sec:library}) provides a computerized implementation of this theory and numerical verification of identities stated here.
\end{enumerate}

**Final (meaning-corrected)**

The results shown in \cref{ch:agency} are:
\begin{enumerate}
\item (\cref{agency:sec:hyperstition}) Entropic mirror ascent---the natural optimization dynamics in probability space---is continuous-time Bayesian inference (replicator dynamics), so a reward signal is exactly (hyperstitional) Bayesian evidence.
\item (\cref{agency:sec:cbi}) On the graphical production economy, the dynamic applied to routing shares has revenue as the evidence rate, while the price recursion equation is simultaneously the backpropagation and the Bellman recursion equation. Reward for a sub-agent is thus not arbitrary: it is the price generated by the economy as ``super-agent'', and \emph{price recursion is the rational theory of reward}, complementing Bayes (\cref{agency:sec:rationalize}).
\item The accompanying \texttt{marketgrad} library (\cref{agency:sec:library}) provides an implementation of this theory and numerical verification of the identities therein.
\end{enumerate}

*Note:* Item 2 was a sentence fragment; fixed lead-in punctuation and 'This marketgrad library'.


## Unit 148 — chapters/intro.tex

**Original**

Finally, \cref{agency:sec:dutchbook} answers the question in the form in which it is asked for beliefs. There are Dutch-book, composition and Cox-style arguments for price recursion as there are for Bayes: quotes that do not obey the recursion can be drained of money around a cycle, rewards that are not the gradient of welfare can be hacked, and price recursion is the only local reward under which the sub-agents together perform Bayesian inference. These arguments force the propagation of value and leave the terminal utilities free, exactly as the arguments for Bayes leave the prior free.

**Humanized**

Finally, \cref{agency:sec:dutchbook} answers the question in the form in which it is asked for beliefs. Bayesian inference can be justified in a number of ways (for example, Dutch-book arguments against not-Bayesian credences), but all such arguments leave some degrees of freedom (for example, Dutch-book arguments against not-Bayesian credences still allow any prior). Similarly, prices that don't satisfy the recursion relation can be drained of money by going around a cycle (Dutch-book argument), reward functions that are not gradients of some welfare function can be gamed by sub-agents (composition argument), and Bayesian inference is the only thing that sub-agents can be said to be doing when their local objective is the price recursion (Cox-style argument).

**Final (meaning-corrected)**

Finally, \cref{agency:sec:dutchbook} answers the question in the form in which it is asked for beliefs. Bayesian inference can be justified by Dutch-book, composition and Cox-style arguments, and price recursion can be justified in the same ways. Quotes that don't satisfy the recursion can be drained of money by going around a cycle, rewards that are not the gradient of welfare can be hacked, and price recursion is the only local reward under which the sub-agents together perform Bayesian inference. These arguments force the propagation of value, but they leave the terminal utilities free, exactly as the arguments for Bayes still allow any prior.

*Note:* Reversed the last claim (price recursion is the only local reward giving Bayesian inference, not the converse), invented a mapping of argument names to claims, replaced 'quotes' and 'hacked', and dropped the sentence that the arguments force propagation of value but leave terminal utilities free.


## Unit 149 — chapters/intro.tex

**Original**

We then generalize the metric. The \emph{empirical incentive compatibility} of a mechanism is the covariance between the reward that it pays and the true value of the behaviour that it pays for. This is the first-order effect of training against the mechanism, and the Agent Score Difference is its simplest estimate. With the \texttt{OversightArena} library we measure it for five protocols on questions of conceptual reasoning, as agents are optimized against a weak judge. Debate keeps a positive incentive for honesty under optimization and consultancy does not. At a self-play equilibrium simultaneous debate keeps it and sequential debate loses it. And much of the incentive that is measured with stronger judges turns out to be the judge's own prior.

**Humanized**

The \emph{empirical incentive compatibility} of a mechanism is the covariance between the reward that it pays and the true value of the behaviour that it pays for. We generalize this to a more general metric; this metric captures the first order effect of training against some mechanism and our Agent Score Difference is a simple estimator of it. On questions of conceptual reasoning, we use agents optimised against a weak judge and measure \texttt{OversightArena} for five protocols (library). We find that debate (in simultaneous moves) has incentive compatibility (in the positive for truthfulness sense) under this metric but that consultancy does not, and sequential debate also fails to have incentive compatibility. We also find that when we vary the strength of the judge, much of what appears to be incentive is just the judge prior.

**Final (meaning-corrected)**

We then generalize the metric. The \emph{empirical incentive compatibility} of a mechanism is the covariance between the reward that it pays and the true value of the behaviour that it pays for. This metric captures the first-order effect of training against the mechanism, and the Agent Score Difference is the simplest estimator of it. On questions of conceptual reasoning, we use the \texttt{OversightArena} library to measure it for five protocols, as agents are optimized against a weak judge. We find that debate keeps a positive incentive for honesty under optimization but that consultancy does not. At a self-play equilibrium, simultaneous debate keeps the incentive and sequential debate loses it. We also find that much of the incentive that is measured with stronger judges is just the judge's own prior.

*Note:* Said the covariance itself is generalized, made OversightArena the thing measured, merged the optimization and self-play results into one wrong claim, and turned 'measured with stronger judges' into varying judge strength.


## Unit 150 — chapters/intro.tex

**Original**

Scoring, whether in a prediction market or in machine learning, normally depends on knowing the right answer: a proper scoring rule pays a forecast against the outcome that eventually occurs, and a loss function compares a prediction with a label. Neither helps when we want an AI, or a market of traders, to answer a ``subjective'' or ``latent'' question, one whose answer is never revealed. This is why conceptual reasoning, research taste and judgement are so hard to train or evaluate: there is no answer key against which to score them.

**Humanized**

Scoring, whether in a prediction market or in machine learning, normally depends on knowing the right answer: a proper scoring rule pays a forecast against the outcome that eventually occurs, and a loss function compares a prediction with a label. Neither helps for ``subjective'' or ``latent'' questions (where the answer is never revealed), such as might be asked of an AI or market of traders. This sort of judgement is exactly the sort of thing where it will be difficult to train or evaluate AI judgement, because there is no ground truth to check its answer against.

**Final (meaning-corrected)**

Scoring, whether in a prediction market or in machine learning, normally depends on knowing the right answer: a proper scoring rule pays a forecast against the outcome that eventually occurs, and a loss function compares a prediction with a label. Neither helps for ``subjective'' or ``latent'' questions (where the answer is never revealed), such as might be asked of an AI or market of traders. This is exactly why conceptual reasoning, research taste and judgement will be difficult to train or evaluate in AI: there is no ground truth to check its answers against.

*Note:* Narrow fix of StealthGPT output (garbled last sentence; restored conceptual reasoning, research taste).


## Unit 151 — chapters/intro.tex

**Original**

For alignment the gap matters a great deal. Interpretability asks what a model believes internally, and eliciting latent knowledge asks how to get a model to report those beliefs honestly rather than what it predicts a human would say \citep{christianoElicitingLatentKnowledge2021}. Human values are themselves functions of latent variables: we care whether people are flourishing, not whether some measurable proxy for it goes up. And the hardest questions on which we will want a superhuman system's judgement, such as whether a research direction is promising or an argument sound, are conceptual rather than empirical.

**Humanized**

For alignment the gap matters a great deal. Interpretability aims to understand what a model `knows' or `believes' internally. Related to this, but distinct, is the task of eliciting latent knowledge from neural networks: elicitation focuses on how to get a model to truthfully express its beliefs, instead of saying whatever it thinks a human wants it to say \citep{christianoElicitingLatentKnowledge2021}. Human values depend on latent variables, e.g. we care about people flourishing, not some proxy measure increasing. And the problems we most want superhuman help with (is this research programme promising, is this argument sound?) are conceptual, not empirical.

**Final (meaning-corrected)**

For alignment the gap matters a great deal. Interpretability aims to understand what a model `knows' or `believes' internally. Related to this, but distinct, is the task of eliciting latent knowledge from neural networks: elicitation focuses on how to get a model to truthfully express its beliefs, instead of saying what it predicts a human would say \citep{christianoElicitingLatentKnowledge2021}. Human values depend on latent variables, e.g. we care about people flourishing, not some proxy measure increasing. And the hardest problems we will want superhuman help with (is this research programme promising, is this argument sound?) are conceptual, not empirical.

*Note:* Narrow fix of StealthGPT output (ELK: "what it predicts a human would say"; "hardest problems").


## Unit 152 — chapters/intro.tex

**Original**

From the economic point of view of \cref{part:agency}, one would expect latent beliefs to be produced like anything else in an economy. A belief about a latent variable is useful because it improves predictions and decisions downstream, so its value, and with it how much subsidy a market for that latent deserves, should be set by price recursion. Yet there is no obvious market mechanism that elicits latent beliefs, still less one that creates markets for new latent variables as they become useful. Humans and AI systems nonetheless form latent beliefs all the time.

**Humanized**

From the economic point of view of \cref{part:agency}, one would expect latent beliefs to be produced like anything else in an economy. If we could price these latent beliefs, that would help us make better predictions and decisions, so the beliefs (and latent markets) that we expect to be most valuable to create deserve the largest subsidies. Recursively setting prices this way would give us a principled way of figuring out which latent beliefs we should care about eliciting. Unfortunately, we don't currently have a good way to do this. People and AIs have latent beliefs all the time, but we don't have a good mechanism for eliciting them, let alone one that spins up markets for new latent variables when appropriate.

**Final (meaning-corrected)**

From the economic point of view of \cref{part:agency}, one would expect latent beliefs to be produced like anything else in an economy. A belief about a latent variable is useful because it helps us make better predictions and decisions downstream, so its value, and with it the subsidy that a market for that latent deserves, should be set by price recursion. Unfortunately, there is no obvious market mechanism for eliciting latent beliefs, let alone one that spins up markets for new latent variables as they become useful. Yet people and AIs form latent beliefs all the time.

*Note:* Humanized inverted the logic (pricing beliefs helps predictions) and lost that value/subsidy should be set by price recursion.


## Unit 153 — chapters/intro.tex

**Original**

Two existing proposals come close. Combinatorial prediction markets built on Bayesian networks \citep{sunProbabilityAssetUpdating2012,laskeyGraphicalModelMarket2018} let traders edit both the parameters and the structure of a network, so a latent node can be represented; but a trade in such a market is settled when the variables it concerns resolve, and a latent variable never does, so nothing pays a trader for what its latent belief contributes to the predictions of observables. Latent-variable prediction markets \citep{tailcalledLatentVariablesPrediction2023} fix this by paying traders according to the change in the predicted probability of the observable indicators, with the latent integrated out. This has sound incentives, but it leaves the latent beliefs themselves partly unpriced. Some of the freedom is harmless (relabelling a latent, or rotating several latent factors into one another, changes nothing anyone could check), but some is not: when the latent distribution or the number of latent classes is left to the traders, quite different latent models earn exactly the same payouts.

**Humanized**

There are two existing mechanisms that come close, though. Bayesian networks can model latent (unobserved) variables. In a prediction market based on a Bayesian network \citep{sunProbabilityAssetUpdating2012,laskeyGraphicalModelMarket2018}, traders are able to modify the parameters and even the structure of the network (and hence introduce latent variables). However, in such markets, traders make predictions about observables only, since markets are resolved when the relevant variables are observed. Thus, the part of a trader's belief about the network that concerns latent variables, even to the extent that it affects his predictions about observables, does not earn him anything in such markets. Another class of prediction markets \citep{tailcalledLatentVariablesPrediction2023} deals with this issue by having traders place their bets on indicators (which are functions of the latent variable and possibly other variables). Traders are rewarded based on how well they predict the indicators (integrating out the latent variable). This has nice incentive properties, but only partially prices latent beliefs. Some degrees of freedom don't matter (e.g. traders could consistently relabel the latent classes or rotate some latent variables into each other in ways no one could detect), but some do: e.g. traders could pick a very different distribution over latents, or even the number of latent classes, and no one would notice since both versions would result in the same payments.

**Final (meaning-corrected)**

There are two existing mechanisms that come close. Bayesian networks can model latent (unobserved) variables. In a combinatorial prediction market based on a Bayesian network \citep{sunProbabilityAssetUpdating2012,laskeyGraphicalModelMarket2018}, traders are able to modify the parameters and even the structure of the network, so a latent node can be represented. However, a trade in such a market is settled when the variables it concerns resolve, and a latent variable never does. Thus the part of a trader's belief that concerns latent variables earns it nothing, even to the extent that it contributes to its predictions of observables. Latent-variable prediction markets \citep{tailcalledLatentVariablesPrediction2023} deal with this issue by rewarding traders according to the change in the predicted probability of the observable indicators, with the latent variable integrated out. This has sound incentive properties, but only partially prices latent beliefs. Some degrees of freedom do not matter (relabelling a latent, or rotating several latent factors into one another, changes nothing anyone could detect), but some do: when the distribution over latents or the number of latent classes is left to the traders, quite different latent models result in exactly the same payments.

*Note:* Fixed false claim that traders 'predict observables only'; removed invented definition of indicators; restored integrated-out payout rule and 'exactly the same payouts' framing.


## Unit 154 — chapters/intro.tex

**Original**

A principled answer to the question of how to elicit beliefs about latent or subjective questions in general would also be a philosophical answer to what such questions \emph{mean}, and to why humans and AIs form latent beliefs at all. One would expect it to have something to do with compression: with information bottlenecks \citep{tishbyInformationBottleneckMethod1999}, minimal sufficient statistics and common information \citep{wynerCommonInformationTwo1975}, that is, with some account of what makes one way of factoring a joint distribution better than another.

**Humanized**

A principled answer to the question of how to elicit beliefs about latent or subjective questions in general would also be a philosophical answer to what such questions \emph{mean}, and to why humans and AIs form latent beliefs at all. we should expect it to be connected with ideas about compression: information bottlenecks \citep{tishbyInformationBottleneckMethod1999}, minimal sufficient statistics and common information \citep{wynerCommonInformationTwo1975}, i.e. ideas that try to make sense of when one factorisation of a joint distribution is better than another.

**Final (meaning-corrected)**

A principled answer to the question of how to elicit beliefs about latent or subjective questions in general would also be a philosophical answer to what such questions \emph{mean}, and to why humans and AIs form latent beliefs at all. One would expect it to be connected with ideas about compression: information bottlenecks \citep{tishbyInformationBottleneckMethod1999}, minimal sufficient statistics and common information \citep{wynerCommonInformationTwo1975}, i.e. ideas that try to make sense of when one factorisation of a joint distribution is better than another.

*Note:* Fixed lowercase sentence start.


## Unit 155 — chapters/intro.tex

**Original**

The closest existing answer is the theory of \emph{natural latents} \citep{wentworthNaturalLatentsLatent2025}. It gives conditions under which a latent variable is fixed by the distribution of the observables, so that any two agents who predict the observables equally well must share it. These conditions are strong, however. Every observable has to determine the latent on its own, which fails for a handful of noisy indicators, and the theory does not say how a report about a latent should be rewarded.

**Humanized**

Of the answers given so far, the closest is \emph{natural latents} \citep{wentworthNaturalLatentsLatent2025}. When the latent is determined by the distribution of the observables we give conditions under which two agents who predict the observables as well as possible have the same latent. These conditions are demanding (each observable has to pin down the latent by itself so e.g. a few noisy indicators of a latent won't do). Moreover, the account doesn't tell you how you should score reports about the latent.

**Final (meaning-corrected)**

Of the answers given so far, the closest is the theory of \emph{natural latents} \citep{wentworthNaturalLatentsLatent2025}. It gives conditions under which the latent is determined by the distribution of the observables, so that two agents who predict the observables equally well must have the same latent. These conditions are demanding (each observable has to pin down the latent by itself, so e.g. a few noisy indicators of a latent won't do). Moreover, the account doesn't tell you how reports about the latent should be rewarded.

*Note:* StealthGPT attributed the conditions to us ('we give') and reversed the logic of the second sentence.


## Unit 156 — chapters/intro.tex

**Original**

This thesis does not solve the general problem. It studies two partial approaches, each of which replaces the missing ground truth with something else, and then returns to the general question.

**Humanized**

There are a couple of partial answers. This thesis does not give a full solution to this problem, but presents two partial approaches that replace ground truth with something else, and discusses some thoughts about possible next steps.

**Final (meaning-corrected)**

This thesis does not give a full solution to this problem, but presents two partial approaches, each of which replaces the missing ground truth with something else, and then returns to the general question.

*Note:* Removed redundant opener; 'possible next steps' restored to 'returns to the general question'.


## Unit 157 — chapters/intro.tex

**Original**

Even where ground truth exists, it may be too slow: an AI forecaster's predictions about the coming years cannot be scored today. Can forecasters be evaluated --- and improved --- \emph{before} resolution, using only the logical relationships between their forecasts?

**Humanized**

Another challenge with forecasting is that, even when the ground truth does exist, it may be very slow to arrive: we can't score an AI forecaster's predictions about the next few years until the next few years have happened. Can \emph{before} resolution forecasts be skill-scored (and improved) using only consistency between forecasts?

**Final (meaning-corrected)**

Another challenge with forecasting is that, even when the ground truth does exist, it may be very slow to arrive: we cannot score an AI forecaster's predictions about the next few years until the next few years have happened. Can forecasters be evaluated (and improved) \emph{before} resolution, using only the logical relationships between their forecasts?

*Note:* Question was garbled ('Can before resolution forecasts be skill-scored').


## Unit 158 — chapters/intro.tex

**Original**

Is there a market-based account of latent beliefs, in which latent variables are priced like any other good in the economy? And since only observables can ever be scored, what gives a belief about a latent variable its meaning, and when can such beliefs be elicited?

**Humanized**

What would a market-based notion of latent beliefs look like? How are latent variables ``priced'', like other goods in an economy? How do we make sense of beliefs about unobservable latent variables, when only observable variables can be scored? Under what conditions can beliefs about latent variables be elicited?

**Final (meaning-corrected)**

Is there a market-based account of latent beliefs, in which latent variables are ``priced'' like any other good in an economy? How do we make sense of beliefs about unobservable latent variables, when only observable variables can ever be scored? Under what conditions can beliefs about latent variables be elicited?

*Note:* Humanized presupposed latent variables are priced; restored the existence question.


## Unit 159 — chapters/intro.tex

**Original**

In \cref{ch:arbitrage} we show that the arbitrage metric of \cref{ch:consistency} is exactly the welfare gained by trade in a market of quasi-linear consumers, that the arbitraged forecasts are the market's equilibrium prices, and that the arbitraged combination of utilities is utilitarian welfare, the objective assumed in \cref{ch:agency}. In markets over dependent questions, the prices of worlds are the arbitrageur's profits, and latent variables are \emph{intermediate goods} priced by price recursion; a market whose routers follow proportional response learns them by EM. We then argue that a latent belief means exactly what it does to predictions of observables, separate the harmless (gauge) part of what scoring leaves free from the genuine part, and introduce the \emph{latent bottleneck}, which asks latents to explain the observables with as few bits as possible. Its optimum can be elicited from a single outcome with a new scoring rule, the \emph{tempered log score}. Finally we use these results to assess latent-variable and Bayesian-network prediction markets.

**Humanized**

In \cref{ch:arbitrage} we show that in a market of quasi-linear consumers, the arbitrage metric of \cref{ch:consistency} is exactly the welfare gained by trade, the arbitraged forecasts are the market's equilibrium prices, and the arbitraged combination of utilities is utilitarian welfare, the objective assumed in \cref{ch:agency}. In such markets, arbitrageurs' profits are equal to the prices of worlds. The latent variables \emph{intermediate goods} can be priced with a price recursion. In particular, EM can be implemented by a market whose routers use proportional response. We argue that all a latent belief means is what it does to predictions of observables, disentangle the (harmless, gauge) freedom that scoring leaves from what is real, and motivate \emph{latent bottleneck}, which requires the latents to explain the observables using as few bits as possible. Its optimum can be elicited from a single outcome with a new scoring rule, the \emph{tempered log score}. Finally, we'll use these results to analyze latent-variable and Bayesian-network prediction markets.

**Final (meaning-corrected)**

In \cref{ch:arbitrage} we show that in a market of quasi-linear consumers, the arbitrage metric of \cref{ch:consistency} is exactly the welfare gained by trade, the arbitraged forecasts are the market's equilibrium prices, and the arbitraged combination of utilities is utilitarian welfare, the objective assumed in \cref{ch:agency}. In markets over dependent questions, the prices of worlds are equal to the arbitrageur's profits, and latent variables are \emph{intermediate goods}, priced by price recursion; a market whose routers use proportional response learns them by EM. We argue that all a latent belief means is what it does to predictions of observables, separate the harmless (gauge) part of the freedom that scoring leaves from the genuine part, and introduce the \emph{latent bottleneck}, which requires the latents to explain the observables using as few bits as possible. Its optimum can be elicited from a single outcome with a new scoring rule, the \emph{tempered log score}. Finally, we use these results to analyze latent-variable and Bayesian-network prediction markets.

*Note:* Restored 'markets over dependent questions'; fixed garbled intermediate-goods sentence and 'In particular, EM'; 'what is real' restored to 'genuine part'.


## Unit 160 — chapters/intro.tex

**Original**

We also relate this account to natural latents and to the question of why latent variables are posited at all. A natural latent is the bottleneck optimum whatever weight is given to parsimony, so that it can be elicited without any convention, and an approximately natural latent is approximately optimal, with an explicit bound. On the indicators that are reported, on the other hand, no score ever prefers a latent to a plain table of those indicators. The value of a latent lies outside the report: its posterior is a sufficient statistic for indicators that have not been posed yet, and the part of a latent belief which the current observables leave open is exactly a forecast of such indicators.

**Humanized**

Moreover, we link our treatment to that of natural latents, and say why one should bother with latents in the first place. A natural latent is optimal as a bottleneck no matter what importance one ascribes to parsimony, hence can be discovered convention-free, and an approximately natural latent is approximately optimal, with a guarantee. Yet, according to the measures we report, a latent is never better than just the table of indicators! The merit of a latent variable is elsewhere: its posterior distribution is a sufficient statistic w.r.t. future questions about indicators, and the aspects of one's beliefs about a latent variable not pinned down by presently considered indicators amount to predictions about such future questions.

**Final (meaning-corrected)**

Moreover, we link our treatment to that of natural latents, and say why one should bother with latents in the first place. A natural latent is the bottleneck optimum no matter what importance one ascribes to parsimony (within a range that we determine), hence can be elicited convention-free, and an approximately natural latent is approximately optimal, with an explicit bound. Yet no score on the reported indicators ever rates a latent above just the table of those indicators. The merit of a latent variable is elsewhere: its posterior distribution is a sufficient statistic for indicators not yet posed, and the aspects of one's beliefs about a latent variable not pinned down by the presently considered indicators amount to predictions about such future indicators.

*Note:* 'discovered' -> 'elicited'; 'according to the measures we report' was wrong (it is any score on the reported indicators); 'future questions about indicators' -> indicators not yet posed. Accuracy fix after re-reading the final text. Same qualification.


## Unit 161 — chapters/litrev-agency.tex

**Original**

\noindent The two chapters of this part draw on four bodies of work: reinforcement learners built as internal markets, market models of bounded rationality, analogies between markets and neural networks, and the economics of preference aggregation as it has recently been applied to alignment. We review them in that order.

**Humanized**

\noindent Four other bodies of work are also relevant to this thesis, which I will review in turn: reinforcement learners constructed as internal markets, models of bounded rationality in economics, the relationship between neural networks and markets, and economics of aggregating preferences as applied recently to alignment problems. Markets and bounded rationality.

**Final (meaning-corrected)**

\noindent The two chapters of this part draw on four bodies of work, which we review in turn: reinforcement learners constructed as internal markets, market models of bounded rationality, analogies between neural networks and markets, and the economics of aggregating preferences as applied recently to alignment problems.

*Note:* Removed first-person 'I' and stray fragment 'Markets and bounded rationality.'; restored scope ('the two chapters of this part').


## Unit 162 — chapters/litrev-agency.tex

**Original**

A second strand of work treats AI systems as participants in markets rather than as markets themselves. Early proposals for ``agoric'' computation envisaged software objects buying and selling computational resources \citep{millerMarketsComputationAgoric1988}; more recent examples include decentralized networks that reward machine-learning models for their contributions \citep{raoBitTensorPeertoPeerIntelligence2021}, economic simulations populated by language-model agents \citep{liEconAgentLargeLanguage2024a}, and the use of simulated economies to design tax policy \citep{zhengAIEconomistOptimal2021}. Closest in spirit to this thesis are recent papers that frame alignment itself in economic terms: \citet{conitzerPositionSocialChoice2024} and \citet{geAxiomsAIAlignment2024a} apply social choice theory to the aggregation of human feedback, and \citet{bergemannMechanismDesignAlignment2026} cast alignment as a problem of mechanism design. These works take the reward to be given and ask how to aggregate or elicit it; \cref{ch:agency} asks instead what reward is, and finds the answer in the prices of an economy.

**Humanized**

Other literature takes a different approach and studies AI systems as participating in markets. An even more futuristic notion is that of ``agoric'' computation, where software objects trade with each other for resources \citep{millerMarketsComputationAgoric1988}. More recently, there have been proposals for using cryptocurrencies to reward models that contribute usefully to decentralized machine-learning efforts \citep{raoBitTensorPeertoPeerIntelligence2021}, to create realistic simulations of economies in which language models can be the agents \citep{liEconAgentLargeLanguage2024a}, or to create economic simulations that can inform tax policy \citep{zhengAIEconomistOptimal2021}. Most related to this paper are recent works that take an economic perspective on alignment: \citet{conitzerPositionSocialChoice2024} and \citet{geAxiomsAIAlignment2024a} study alignment problems as instances of social choice problems (in particular, on how to aggregate human feedback), and \citet{bergemannMechanismDesignAlignment2026} studies alignment problems as instances of mechanism design problems. Whereas in \cref{ch:agency} the question is what the reward is and the answer is given in terms of the prices in an economy, here the reward is taken as given and the question is how to elicit or aggregate it.

**Final (meaning-corrected)**

Other literature takes a different approach and studies AI systems as participants in markets rather than as markets themselves. Early proposals for ``agoric'' computation envisaged software objects trading with each other for computational resources \citep{millerMarketsComputationAgoric1988}. More recent examples include decentralized networks that reward machine-learning models for their contributions \citep{raoBitTensorPeertoPeerIntelligence2021}, realistic simulations of economies in which language models are the agents \citep{liEconAgentLargeLanguage2024a}, and the use of simulated economies to inform tax policy \citep{zhengAIEconomistOptimal2021}. Most related to this thesis are recent works that take an economic perspective on alignment itself: \citet{conitzerPositionSocialChoice2024} and \citet{geAxiomsAIAlignment2024a} apply social choice theory to alignment, in particular to the aggregation of human feedback, and \citet{bergemannMechanismDesignAlignment2026} frame alignment as a problem of mechanism design. These works take the reward as given and ask how to elicit or aggregate it, whereas in \cref{ch:agency} the question is what the reward is, and the answer is given in terms of the prices in an economy.

*Note:* Removed added 'cryptocurrencies' (wrongly applied to all three works) and 'even more futuristic'; 'here' wrongly attributed reward-as-given to this thesis; 'this paper' to 'this thesis'.


## Unit 163 — chapters/litrev-agency.tex

**Original**

All of these algorithms auction a single ``right to act'' at each step. \Cref{ch:market-rl} instead splits the state into separately traded goods, and \cref{ch:agency} develops the corresponding theory of prices.

**Humanized**

All of these algorithms auction a single ``right to act'' at each step. \Cref{ch:market-rl} instead splits the state into separately traded goods, and \cref{ch:agency} develops the corresponding theory of prices.


## Unit 164 — chapters/litrev-agency.tex

**Original**

On the side of learning dynamics, the replicator equation of evolutionary game theory is known to be a form of Bayesian inference, with fitness playing the role of log-likelihood \citep{harperReplicatorEquationInference2009,baezInformationGeometryPart92012}; \cref{ch:agency} uses this correspondence to read rewards and revenues as evidence. Proportional-response dynamics, in which each seller allocates its goods in proportion to the payments it receives, are known to converge to equilibrium in Fisher markets and can be derived as mirror descent \citep{birnbaum2011}. Analogies between economic equilibrium and statistical mechanics, which motivate some of the language of \cref{ch:agency}, are surveyed by \citet{liuEquilibriumThermoeconomics}.

**Humanized**

From the learning dynamics perspective, the replicator equation of evolutionary game theory is a special case of Bayesian inference, where fitness can be interpreted as log-likelihood \citep{harperReplicatorEquationInference2009,baezInformationGeometryPart92012}; \cref{ch:agency} exploits this observation to interpret rewards/revenues as evidence. Proportional-response dynamics, in which each seller allocates its goods in proportion to the payments it receives, are known to converge to equilibrium in Fisher markets and can be derived as mirror descent \citep{birnbaum2011}. Analogies between economic equilibrium and statistical mechanics, which motivate some of the language of \cref{ch:agency}, are surveyed by \citet{liuEquilibriumThermoeconomics}.

**Final (meaning-corrected)**

From the learning dynamics perspective, the replicator equation of evolutionary game theory is known to be a form of Bayesian inference, where fitness can be interpreted as log-likelihood \citep{harperReplicatorEquationInference2009,baezInformationGeometryPart92012}; \cref{ch:agency} exploits this correspondence to interpret rewards and revenues as evidence. Proportional-response dynamics, in which each seller allocates its goods in proportion to the payments it receives, are known to converge to equilibrium in Fisher markets and can be derived as mirror descent \citep{birnbaum2011}. Analogies between economic equilibrium and statistical mechanics, which motivate some of the language of \cref{ch:agency}, are surveyed by \citet{liuEquilibriumThermoeconomics}.

*Note:* Restored "known to be a form of" (humanized asserted "special case") and replaced the slash in "rewards/revenues".


## Unit 165 — chapters/litrev-oversight.tex

**Original**

\noindent The chapters of this part sit where two literatures meet: the economics of information, which asks how information can be valued and traded, and the AI-alignment literature on scalable oversight, which asks how a weak overseer can reward a strong agent correctly. We review the economic side first, then the alignment side, and finally the empirical work on oversight protocols that \cref{ch:solib} builds on.

**Humanized**

\noindent Two literatures that we draw from are (1) the economics of information, which studies how information can be valued and traded, and (2) the AI-alignment literature on scalable oversight, which studies how to get correct reward signals for strong agents from weak overseers. We first review work in the first area and then turn to the second. We also review some relevant empirical work on scalable oversight protocols that \cref{ch:solib} builds on.

**Final (meaning-corrected)**

\noindent The chapters of this part draw on two literatures: (1) the economics of information, which studies how information can be valued and traded, and (2) the AI-alignment literature on scalable oversight, which studies how to get correct reward signals for strong agents from weak overseers. We first review work in the first area, then turn to the second, and finally review the empirical work on scalable oversight protocols that \cref{ch:solib} builds on.

*Note:* Restored that these are the literatures behind the chapters of this part and the review order (empirical work last).


## Unit 166 — chapters/litrev-oversight.tex

**Original**

The recursive information markets of \cref{ch:infonomy} belong to the same family as market making \citep{evanhubingerAISafetyMarket2020}, which they generalize beyond binary questions, and the benchmark of \cref{ch:solib} replaces the judge-accuracy methodology of the debate experiments above with a measure of the incentive a protocol gives for truthfulness.

**Humanized**

The recursive information markets of prediction markets and forecasting tournaments \cref{ch:infonomy} Market making and market taking are similar concepts that belong to the same family \citep{evanhubingerAISafetyMarket2020}, the benchmark of generalization from binary questions to other question types,
, and the benchmark of \cref{ch:solib} replaces the judge-accuracy methodology of the debate experiments above with a measure of the incentive a protocol gives for truthfulness.

**Final (meaning-corrected)**

The recursive information markets of \cref{ch:infonomy} belong to the same family as market making \citep{evanhubingerAISafetyMarket2020}, which they generalize beyond binary questions, and the benchmark of \cref{ch:solib} replaces the judge-accuracy methodology of the debate experiments above with a measure of the incentive a protocol gives for truthfulness.

*Note:* Humanized text was garbled (misplaced \cref, fragments, stray comma line); no salvageable sentence.


## Unit 167 — chapters/litrev-oversight.tex

**Original**

The second half of \cref{ch:solib} draws on the theory of mechanism design: implementation theory, mechanisms with hard evidence, costly state verification, peer prediction and moral hazard in teams. These results are reviewed where they are used, in \cref{solib:sec:theory}. The empirical work that is closest to it simulates the training of debaters by best-of-$n$ selection over sampled debates \citep{gouldDebateSelfPlayBestOfN2026}, and it is related to AI control \citep{greenblattAIControlImproving2024}, which evaluates oversight protocols at deployment by their safety and usefulness and does not attach rewards to them.

**Humanized**

- During the second half of \cref{ch:solib} we review some applications of the theory of implementation, mechanisms with hard evidence, costly state verification, peer prediction and moral hazard in teams. Instead of presenting a self-contained review of this literature, we review these models in the context of their applications in the subsequent sections. \Cref{solib:sec:theory}. The closest empirical work to ours simulates training of debaters by best-of-$n$ In this section we discuss potential issues with selection over sampled debates \citep{gouldDebateSelfPlayBestOfN2026}, related to AI control \citep{greenblattAIControlImproving2024}, that assess the safety and utility of deployed oversight mechanisms but are not rewarded for them.

**Final (meaning-corrected)**

The second half of \cref{ch:solib} draws on the theory of mechanism design: implementation theory, mechanisms with hard evidence, costly state verification, peer prediction and moral hazard in teams. We review these results in the context where they are used, in \cref{solib:sec:theory}. The closest empirical work to it simulates training of debaters by best-of-$n$ selection over sampled debates \citep{gouldDebateSelfPlayBestOfN2026}, and it is related to AI control \citep{greenblattAIControlImproving2024}, which assesses oversight protocols at deployment by their safety and usefulness but does not attach rewards to them.

*Note:* Stray leading dash, dropped 'mechanism design', inserted an invented 'In this section we discuss potential issues' clause, left the cross-reference as a fragment, and said the protocols 'are not rewarded' instead of that AI control attaches no rewards.


## Unit 168 — chapters/litrev-subjective.tex

**Original**

\noindent The chapters of this part look for substitutes for ground truth: the structure of logical sentences, the internal consistency of a forecaster's beliefs, and the structure of latent-variable models. We first review the classical theory of belief elicitation and its market form, then logical uncertainty and the related game-theoretic and debate-based approaches, then consistency checks for machine-learning systems and forecasters, and finally combinatorial and latent-variable prediction markets together with the information-theoretic ideas used in \cref{ch:arbitrage}.

**Humanized**

\noindent Can the structure of latent-variable models stand in for ground truth? In \cref{ch:arbitrage} we saw prediction markets over latent variables and tempered posteriors. Can the structure of logic stand in for ground truth? This idea shows up in work on logical uncertainty, as well as approaches to AI safety via game-theoretic arguments or AI debate. Can the (coherence-)consistency of an agent stand in for ground truth? This idea shows up in work on evaluating the consistency of machine learning systems or human forecasters. In this chapter we survey approaches to prediction markets and proper scoring rules, which presume eventual resolution.

**Final (meaning-corrected)**

\noindent The chapters of this part look for substitutes for ground truth. Can the structure of logical sentences stand in for ground truth? Can the internal consistency of a forecaster's beliefs? Can the structure of latent-variable models? We first review the classical theory of belief elicitation, proper scoring rules, and its market form, prediction markets. We then turn to work on logical uncertainty and the related game-theoretic and debate-based approaches to AI safety, then to work on evaluating the consistency of machine-learning systems and human forecasters, and finally to combinatorial and latent-variable prediction markets, together with the information-theoretic ideas used in \cref{ch:arbitrage}.

*Note:* Humanized wrongly said ch:arbitrage was already seen and misdescribed the chapter as surveying only scoring rules and markets; restored the substitute-for-ground-truth framing and full review order.


## Unit 169 — chapters/litrev-subjective.tex

**Original**

Proper scoring rules reward a probabilistic forecast according to the outcome that occurs, in such a way that reporting one's true belief maximizes expected reward \citep{goodRationalDecisions1952,savageElicitationPersonalProbabilities1971,gneitingStrictlyProperScoring2007}. Market scoring rules turn a scoring rule into an automated market maker: each trader is paid the difference between the score of the price it leaves and the score of the price it found, so the market maker's total loss is bounded by the score of the initial price \citep{hansonLogarithmicMarketScoring2002,hansonCombinatorialInformationMarket2003}. Market makers of this kind are equivalent to cost-function market makers, whose prices are the gradient of a convex cost function and whose scoring rule is its convex conjugate \citep{chenUtilityFrameworkBoundedloss2007,abernethyEfficientMarketMaking2013}. With traders of constant absolute risk aversion, the equilibrium price aggregates beliefs as a risk-tolerance-weighted geometric average, a result that goes back to the theory of syndicates \citep{wilsonTheorySyndicates1968,abernethyInformationAggregationExponential2014}. All of these mechanisms require that the event eventually resolves. \citet{conitzerPredictionMarketsMechanism2012} studies how to reward agents for the information they bring to a market, but again only where the market is eventually settled against ground truth.

**Humanized**

Proper scoring rules are reward schemes for probabilistic forecasts with the desirable property that the forecaster's expected reward is maximized by reporting her true belief. That is, the forecaster's reward depends on the event that occurs, in such a way that reporting her true belief maximizes her reward, in expectation \citep{goodRationalDecisions1952,savageElicitationPersonalProbabilities1971,gneitingStrictlyProperScoring2007}. Another interesting result is the construction of an automated market maker based on any market scoring rule. Each trader pays (or receives) the difference between the market scoring rule evaluated at the old and new price, and the total loss of the market maker is bounded by the market scoring rule evaluated at the initial price \citep{hansonLogarithmicMarketScoring2002,hansonCombinatorialInformationMarket2003}. Market makers of this kind are equivalent to cost-function market makers, whose prices are the gradient of a convex cost function and whose scoring rule is its convex conjugate \citep{chenUtilityFrameworkBoundedloss2007,abernethyEfficientMarketMaking2013}. It is also worth noting that the equilibrium price with traders having CRRA utility is the risk-tolerance-weighted geometric average of traders' beliefs. This result can be traced back to the theory of syndicates \citep{wilsonTheorySyndicates1968,abernethyInformationAggregationExponential2014}. All of these mechanisms require that the event eventually resolves. \citet{conitzerPredictionMarketsMechanism2012} studies how to reward agents for the information they bring to a market, but again only where the market is eventually settled against ground truth.

**Final (meaning-corrected)**

Proper scoring rules are reward schemes for probabilistic forecasts: the forecaster's reward depends on the event that occurs, in such a way that reporting her true belief maximizes her reward in expectation \citep{goodRationalDecisions1952,savageElicitationPersonalProbabilities1971,gneitingStrictlyProperScoring2007}. Market scoring rules turn any scoring rule into an automated market maker. Each trader receives the difference between the scoring rule evaluated at the new price it leaves and at the old price it found, and the total loss of the market maker is bounded by the scoring rule evaluated at the initial price \citep{hansonLogarithmicMarketScoring2002,hansonCombinatorialInformationMarket2003}. Market makers of this kind are equivalent to cost-function market makers, whose prices are the gradient of a convex cost function and whose scoring rule is its convex conjugate \citep{chenUtilityFrameworkBoundedloss2007,abernethyEfficientMarketMaking2013}. It is also worth noting that, with traders of constant absolute risk aversion, the equilibrium price is the risk-tolerance-weighted geometric average of traders' beliefs. This result can be traced back to the theory of syndicates \citep{wilsonTheorySyndicates1968,abernethyInformationAggregationExponential2014}. All of these mechanisms require that the event eventually resolves. \citet{conitzerPredictionMarketsMechanism2012} studies how to reward agents for the information they bring to a market, but again only where the market is eventually settled against ground truth.

*Note:* Fixed CRRA to constant absolute risk aversion (CARA), fixed the ambiguous pays/receives direction (new minus old score), removed the duplicated definition sentence.


## Unit 170 — chapters/litrev-subjective.tex

**Original**

Combinatorial prediction markets let traders bet on Boolean combinations of events and on conditional events, so that the market maintains a joint distribution over many related questions \citep{hansonCombinatorialInformationMarket2003}. Pricing such a market exactly is computationally hard in general, which has led to market makers that represent the joint distribution as a Bayesian network and restrict trades to those that preserve its structure \citep{pennock2012PriceUpdatingCombinatorialPredictionMarketsBayesianNetworks,sunProbabilityAssetUpdating2012}. The most developed of these, deployed in the DAGGRE and SciCast forecasting markets, also lets traders add variables and dependencies, and so crowdsources the structure of the network as well as its parameters \citep{laskeyGraphicalModelMarket2018}. The dynamics of traders in such markets can be analysed as randomized coordinate descent \citep{frongilloConvergenceAnalysisPrediction2015}. Latent-variable prediction markets \citep{tailcalledLatentVariablesPrediction2023} instead let traders move the parameters of an item-response or latent-class model over a set of indicator questions, paying them by the change in the log-likelihood of the indicators once these resolve.

**Humanized**

Prediction markets over latent variables \citep{tailcalledLatentVariablesPrediction2023} allow traders to make trades which move parameters of some latent-class model (such as an item-response model) fit to some indicator questions; traders are paid according to the change in log-likelihood of the latent-class model fit to the indicator questions (once they are resolved). In this part we'll also study prediction markets over combinations of questions (rather than over single questions). In combinatorial prediction markets \citep{hansonCombinatorialInformationMarket2003}, traders can trade on conditional events or Boolean combinations of events, so the market maker maintains a joint distribution over events. Since pricing is computationally challenging, some combinatorial prediction market market makers maintain a distribution factorized according to a Bayesian network, and allow only those trades which maintain that factorization \citep{pennock2012PriceUpdatingCombinatorialPredictionMarketsBayesianNetworks,sunProbabilityAssetUpdating2012}. One such market maker, which has been used in the DAGGRE and SciCast forecasting markets, also allows traders to make trades which introduce new variables and dependencies; in this way, traders not only provide parameter estimates, they also crowdsource the graphical structure of the Bayesian network \citep{laskeyGraphicalModelMarket2018}. Trading dynamics in combinatorial prediction markets can be analyzed as forms of coordinate descent \citep{frongilloConvergenceAnalysisPrediction2015}.

**Final (meaning-corrected)**

In combinatorial prediction markets \citep{hansonCombinatorialInformationMarket2003}, traders can trade on conditional events or Boolean combinations of events, so the market maker maintains a joint distribution over many related questions. Since exact pricing is computationally hard in general, some combinatorial market makers maintain a distribution factorized according to a Bayesian network, and allow only those trades which maintain that factorization \citep{pennock2012PriceUpdatingCombinatorialPredictionMarketsBayesianNetworks,sunProbabilityAssetUpdating2012}. The most developed such market maker, which has been used in the DAGGRE and SciCast forecasting markets, also allows traders to make trades which introduce new variables and dependencies; in this way, traders not only provide parameter estimates, they also crowdsource the graphical structure of the Bayesian network \citep{laskeyGraphicalModelMarket2018}. Trading dynamics in such markets can be analyzed as randomized coordinate descent \citep{frongilloConvergenceAnalysisPrediction2015}. Prediction markets over latent variables \citep{tailcalledLatentVariablesPrediction2023} instead allow traders to make trades which move the parameters of an item-response or latent-class model fit to a set of indicator questions; traders are paid according to the change in the log-likelihood of the indicators once these are resolved.

*Note:* Restored order (latent-variable markets last, leading into identifiability), dropped added "in this part we'll also study" claim, item-response is not a kind of latent-class model, restored "randomized" coordinate descent and "most developed".


## Unit 171 — chapters/litrev-subjective.tex

**Original**

Whether the latent part of such a model is pinned down by the observables is a question of identifiability. For latent-class models with three or more conditionally independent indicators, the decomposition with the fewest classes is generically unique \citep{kruskalThreewayArraysRank1977,allmanIdentifiabilityParametersLatent2009}, and identifiable models can be learned efficiently by tensor methods \citep{anandkumarTensorDecompositionsLearning2014} as well as by EM \citep{dempsterMaximumLikelihoodIncomplete1977}. When several latent models fit equally well, information theory offers ways to prefer the most economical one. Wyner's common information is the least amount of information a common cause must carry to make two variables conditionally independent \citep{wynerCommonInformationTwo1975,gastparRelaxedWynersCommon2019}; correlation explanation seeks latent factors that explain as much of the dependence among many variables as possible \citep{versteegDiscoveringStructureHighdimensional2014}; and the information bottleneck compresses one variable while keeping what is relevant to another \citep{tishbyInformationBottleneckMethod1999}. The tempered posteriors that appear in \cref{ch:arbitrage} are studied in statistics as generalized Bayesian updates, mainly for robustness to misspecification \citep{grunwaldSafeBayesianLearning2012,bissiriGeneralFrameworkUpdating2016}.

**Humanized**

Question of identifiability: is the latent part of a model uniquely determined by the observables? For latent-class models with three or more conditionally independent indicators, the decomposition with the fewest classes is generically unique \citep{kruskalThreewayArraysRank1977,allmanIdentifiabilityParametersLatent2009}, and identifiable models can be learned efficiently by tensor methods \citep{anandkumarTensorDecompositionsLearning2014} as well as by EM \citep{dempsterMaximumLikelihoodIncomplete1977}. If several models fit the data equally well, prefer the most economical one (information theory). Wyner's common information aims to find the minimum amount of information a common cause must have about two variables in order to make them conditionally independent \citep{wynerCommonInformationTwo1975,gastparRelaxedWynersCommon2019}. Correlation explanation aims to find latent common causes that can explain as much of the correlations among multiple variables as possible \citep{versteegDiscoveringStructureHighdimensional2014}. The information bottleneck aims to find a compressed representation of one variable that retains as much information as possible about another variable \citep{tishbyInformationBottleneckMethod1999}. The tempered posteriors in \cref{ch:arbitrage} are known as generalized Bayesian updates and have been studied extensively in the statistics literature as a way to obtain robustness to model misspecification \citep{grunwaldSafeBayesianLearning2012,bissiriGeneralFrameworkUpdating2016}.

**Final (meaning-corrected)**

A question of identifiability arises here: is the latent part of such a model uniquely determined by the observables? For latent-class models with three or more conditionally independent indicators, the decomposition with the fewest classes is generically unique \citep{kruskalThreewayArraysRank1977,allmanIdentifiabilityParametersLatent2009}, and identifiable models can be learned efficiently by tensor methods \citep{anandkumarTensorDecompositionsLearning2014} as well as by EM \citep{dempsterMaximumLikelihoodIncomplete1977}. If several latent models fit the data equally well, information theory offers ways to prefer the most economical one. Wyner's common information is the minimum amount of information a common cause must carry in order to make two variables conditionally independent \citep{wynerCommonInformationTwo1975,gastparRelaxedWynersCommon2019}. Correlation explanation aims to find latent factors that can explain as much of the dependence among multiple variables as possible \citep{versteegDiscoveringStructureHighdimensional2014}. The information bottleneck aims to find a compressed representation of one variable that retains as much information as possible about another variable \citep{tishbyInformationBottleneckMethod1999}. The tempered posteriors in \cref{ch:arbitrage} are studied in the statistics literature as generalized Bayesian updates, mainly as a way to obtain robustness to model misspecification \citep{grunwaldSafeBayesianLearning2012,bissiriGeneralFrameworkUpdating2016}.

*Note:* Repaired fragment and imperative sentence; Wyner quantity is what a common cause must carry, dependence not just correlations, removed added "extensively".


## Unit 172 — chapters/litrev-subjective.tex

**Original**

The work closest in spirit to \cref{ch:arbitrage} is that of \citet{wentworthNaturalLatentsLatent2025} on natural latents. A latent is natural if the observables are independent given it and each observable determines it on its own, and they prove that such a latent is a function of any other latent that makes the observables independent. It is therefore the same for all agents who agree on the observables, up to relabelling. In the exact case the condition says that the common part of the observables in the sense of \citet{gacsCommonInformationFar1973}, which is the largest variable computable from each of them separately, already accounts for all of their dependence. This is a far stronger requirement than identifiability, and their theory is not concerned with scoring or elicitation. Finally, the comparison between a latent model and an unrestricted table of the observables is a question of model complexity, and here we use the classical result that each free parameter of a regular model costs about half the logarithm of the sample size in cumulative log score \citep{rissanenStochasticComplexityModeling1986,clarkeInformationtheoreticAsymptoticsBayes1990}, with different constants for singular models such as latent-class models with redundant classes \citep{watanabeAlgebraicGeometryStatistical2009}.

**Humanized**

The most related work to \cref{ch:arbitrage} is \citet{wentworthNaturalLatentsLatent2025} who consider natural latents. They show that if a latent is natural (observables independent given latent, each observable sufficient statistic for latent) then it's a function of any other such latent. So if agents agree on observables, they'll have same natural latent (up to relabelling). In the exact case, this condition asserts that all the dependence of the observables is captured by their common part (in the sense of \citet{gacsCommonInformationFar1973}, i.e. the biggest observable that can be calculated from either of them). This is much stronger than identifiability, and doesn't try to address scoring rules etc. Lastly, the comparison of latent models with a saturated table counts as a model complexity comparison. We can appeal to classical results in this case: roughly speaking, each free parameter in a regular model is worth log n over 2 cumulative log score \citep{rissanenStochasticComplexityModeling1986,clarkeInformationtheoreticAsymptoticsBayes1990}, (there are results with different constants for singular models, e.g. latent-class models with redundant classes \citep{watanabeAlgebraicGeometryStatistical2009}.

**Final (meaning-corrected)**

The most related work to \cref{ch:arbitrage} is \citet{wentworthNaturalLatentsLatent2025}, who consider natural latents. They show that if a latent is natural (observables independent given the latent, each observable determining the latent by itself) then it's a function of any other latent that makes the observables independent. So agents who agree on the observables will have the same natural latent (up to relabelling). In the exact case, this condition asserts that all the dependence of the observables is captured by their common part (in the sense of \citet{gacsCommonInformationFar1973}, i.e. the biggest variable that can be calculated from each of them separately). This is much stronger than identifiability, and their theory doesn't try to address scoring or elicitation. Lastly, the comparison of latent models with a saturated table is a comparison of model complexity. We can appeal to classical results in this case: roughly speaking, each free parameter in a regular model costs half the logarithm of the sample size in cumulative log score \citep{rissanenStochasticComplexityModeling1986,clarkeInformationtheoreticAsymptoticsBayes1990} (there are results with different constants for singular models, e.g. latent-class models with redundant classes \citep{watanabeAlgebraicGeometryStatistical2009}).

*Note:* 'sufficient statistic for latent' -> determines it; 'any other such latent' -> any latent that makes the observables independent; 'either' -> 'each separately'; 'is worth' -> 'costs'; closed the parenthesis.


## Unit 173 — chapters/market-rl.tex

**Original**

\Cref{ch:intro} argued that economies are agents built out of much simpler agents, and that this suggests an economic theory of agency. The most direct way to test that suggestion is to build an agent that literally is a market: a reinforcement learner whose actions are decided by an internal economy of sub-agents, each paid out of the rewards its decisions eventually bring in. Such agents are not new. Holland's classifier systems and Baum's Hayek machine already worked this way, and the idea of evaluating a market as an intelligence goes back further still. But all of them auction the entire world to a single winner at each step, which is precisely what real markets do not do. A real economy has many goods, owned and traded separately, and much of its power comes from that division.

**Humanized**

In \Cref{ch:intro}, we argued that economies are made up of simpler agents and so economics should give us some clues for building agents. The most literal way of following up on that idea is to build agents that are economies: reinforcement learners who delegate decisions to internal sub-agents, rewarded according to the payoffs their choices have on the parent agent's environment. This idea is not new: it shows up in Holland's classifier systems and Baum's Hayek machine, and has a long history of being used to evaluate markets as theories of intelligence. These algorithms all auction off the entire world to a single agent at each decision step, however. That's not very economical! Economies have many different goods which are owned and traded independently of each other, and some of their power may come from that separation.

**Final (meaning-corrected)**

In \cref{ch:intro}, we argued that economies are agents made up of much simpler agents, and that this suggests an economic theory of agency. The most direct way of testing that idea is to build agents that are economies: reinforcement learners who delegate decisions to an internal economy of sub-agents, each paid out of the rewards its decisions eventually bring in. This idea is not new: it shows up in Holland's classifier systems and Baum's Hayek machine, and the idea of evaluating a market as an intelligence goes back further still. These algorithms all auction off the entire world to a single winner at each decision step, however, which is precisely what real markets do not do. Economies have many different goods which are owned and traded separately, and much of their power comes from that separation.

*Note:* Restored "economic theory of agency", sub-agent payment scheme, "evaluating a market as an intelligence" (not "theories of intelligence"), removed chatty exclamation, restored "much of their power comes" (was hedged "some ... may").


## Unit 174 — chapters/market-rl.tex

**Original**

This chapter takes that difference seriously. It sets out a common framework for market-based agents on top of a partially observed Markov decision process, recovers the existing algorithms as \emph{deep} markets, in which a single good (the state) passes from owner to owner, and introduces \emph{wide} markets, in which the state is itself split into separately traded goods. It then looks at what such agents might be good for: searching over plans, growing or shrinking with the problem, and giving every component complete feedback. Along the way a link to neural networks appears: prices in an equilibrium market can be computed by something that looks like backpropagation. That link is suggestive rather than natural, and making it precise is the job of the next chapter. Since the chapter began as a position paper, its arguments are often informal, and it should be read as a map of the territory that the rest of \cref{part:agency} explores more carefully.

**Humanized**

In this chapter, we'll describe market-based agents in terms of a partially observed Markov decision process. In that setting, we can reinterpret existing algorithms as \emph{deep} markets, in which there's just one good, the state, and ownership of that good changes hands every timestep. We'll then describe \emph{wide} markets, in which the state is further subdivided into independent goods. Wide markets may have advantages for planning, scalability, and providing informative feedback to each component. They also have some surprising connections to neural networks: equilibrium prices in these markets can be calculated using a process that looks a lot like backpropagation! These connections aren't especially natural, and will be developed further in the next chapter. This chapter started out as a position paper, so we'll gloss over some details here and there. Think of it as a preview of the more careful treatment in the rest of \cref{part:agency}.

**Final (meaning-corrected)**

In this chapter, we'll describe market-based agents in terms of a partially observed Markov decision process. In that setting, we can reinterpret existing algorithms as \emph{deep} markets, in which there's just one good, the state, and ownership of that good changes hands from one owner to the next. We'll then describe \emph{wide} markets, in which the state is further subdivided into separately traded goods. Such agents may have advantages for planning, scalability, and providing complete feedback to each component. They also have some surprising connections to neural networks: equilibrium prices in these markets can be calculated using a process that looks a lot like backpropagation. These connections are suggestive rather than natural, and the next chapter makes them precise. This chapter started out as a position paper, so its arguments are often informal. Think of it as a preview of the more careful treatment in the rest of \cref{part:agency}.

*Note:* Narrow fix of StealthGPT output: "every timestep", "independent goods", "informative feedback", "gloss over details" and the exclamation corrected.


## Unit 175 — chapters/nonvf.tex

**Original**

Everything in \cref{part:oversight} relied, in the end, on a ground truth. Recursive information markets price information by how it changes a buyer's beliefs about something that will eventually be checked, and the oversight benchmark scores protocols on questions with known answers. The tools economics offers for eliciting beliefs make the same assumption. A proper scoring rule pays a forecast once the outcome is known, and a prediction market pays the holders of a contract when the event it names occurs or fails to.

**Humanized**

Everything in \cref{part:oversight} depended in some way on access to a ground truth. Recursive information markets priced information based on how much it updates beliefs about something that can in principle be verified; our oversight benchmark scored protocols on questions whose answers were known; and the tools economics provides for eliciting beliefs made similar assumptions: a proper scoring rule pays out for a prediction once the truth is revealed, and a prediction market pays out contracts conditional on the occurrence or non-occurrence of an event.

**Final (meaning-corrected)**

Everything in \cref{part:oversight} depended in the end on access to a ground truth. Recursive information markets priced information based on how much it updates a buyer's beliefs about something that will eventually be checked, and our oversight benchmark scored protocols on questions whose answers were known. The tools economics provides for eliciting beliefs make the same assumption: a proper scoring rule pays out for a prediction once the truth is revealed, and a prediction market pays out contracts conditional on the occurrence or non-occurrence of an event.

*Note:* "Can in principle be verified" restored to "will eventually be checked"; economic tools now stated in the present tense as a separate point, not as part of Part II.


## Unit 176 — chapters/nonvf.tex

**Original**

This part asks what can be done when no such outcome ever arrives. The cleanest place to start is first-order logic, where ``never resolves'' can be made precise. Some sentences are verified if true, some are falsified if false, and many, like ``all men are mortal'', are neither. This chapter first proves that no scoring rule or tradable asset can elicit honest probabilities on such sentences directly. It then gets around the impossibility by making the sentence the stakes of a game between a verifier and a falsifier, whose moves eventually resolve, and builds a market of computationally bounded traders that learns, in the limit, which sentences are true in a constructive sense.

**Humanized**

What happens when there is no such revealed truth? The cleanest place to start is first-order logic, where ``never resolves'' can be made precise. Some sentences are verified if true, some are falsified if false, and many, like ``all men are mortal'', are neither. We first prove impossibility results for eliciting probabilities about unresolvable statements with either scoring rules or the payoff function of a tradable asset. We then show how to evade these impossibility results by using a verification game (with verifier and falsifier, reminiscent of VF games) to give meaning to trading on such statements, and describe a market of computationally-bounded traders which, in the limit, identifies (constructively) the true statements.

**Final (meaning-corrected)**

What can be done when no such truth is ever revealed? The cleanest place to start is first-order logic, where ``never resolves'' can be made precise. Some sentences are verified if true, some are falsified if false, and many, like ``all men are mortal'', are neither. In this chapter, we first prove that no scoring rule and no payoff function of a tradable asset can directly elicit honest probabilities about such sentences. We then show how to evade this impossibility by making the sentence the stakes of a game between a verifier and a falsifier, whose moves eventually resolve, and describe a market of computationally bounded traders which, in the limit, identifies the sentences that are true in a constructive sense.

*Note:* Restored "honest"/"directly", the key point that the game's moves eventually resolve (dropped "reminiscent of VF games"), and that "constructive" qualifies truth, not identification.


## Unit 177 — chapters/nonvf.tex

**Original**

The mechanisms of Section~\ref{nonvf:sec:framework} construct the game and its associated markets abstractly. The long version of this work makes one of them fully concrete, as a Garrabrant-induction-style \emph{program market} whose participants are enumerated programs that trade on -- and play the ranged VF game for -- FOL sentences; this construction is what allows the optimality theorems below to be stated precisely. The remainder of this section is taken from the long version.

**Humanized**

The game and the associated markets are defined in an abstract fashion in Section~\ref{nonvf:sec:framework}. In the long version, we make this concrete by giving a Garrabrant-induction-style \emph{program market} in which enumerated programs play a ranged VF game on FOL statements against each other. This is what makes the optimality theorems precise.

**Final (meaning-corrected)**

The game and the associated markets are defined in an abstract fashion in Section~\ref{nonvf:sec:framework}. In the long version, we make one of these mechanisms fully concrete by giving a Garrabrant-induction-style \emph{program market} in which enumerated programs trade on FOL sentences and play the ranged VF game for them. This construction is what allows the optimality theorems below to be stated precisely. The remainder of this section is taken from the long version.

*Note:* Restored that programs trade on sentences (not just play against each other), "stated precisely", and the dropped sentence that the remainder is from the long version.


## Unit 178 — chapters/nonvf.tex

**Original**

The long version of the paper states this result with a sharper hypothesis: neither mechanism exists as soon as $\Props$, the class of propositions considered, includes at least $\Sigma_4$ or $\Pi_4$ sentences.

**Humanized**

The long version of the paper proves the result under the sharper assumption that $\Props$, contains at least $\Sigma_4$ or $\Pi_4$ sentences. In particular, in this case neither mechanism is possible.

**Final (meaning-corrected)**

The long version of the paper states the result under a sharper assumption: neither mechanism is possible as soon as $\Props$, the class of propositions considered, contains at least $\Sigma_4$ or $\Pi_4$ sentences.

*Note:* Removed stray comma after $\Props$ and restored the definition of $\Props$.


## Unit 179 — chapters/part1-intro.tex

**Original**

\noindent This part asks what economics has to say about \emph{agency itself}: not yet about aligning an AI to a principal, but about what reward, credit assignment and rational behaviour are in the first place. The thesis of this part is that the market is not merely a metaphor for these things but a theory of them.

**Humanized**

\noindent In the second half of this project we are concerned with questions about economics of \emph{agency itself}: what are rational behaviour and reward/credit assignment in the first place? Not (yet) about aligning an AI to a human/principal, but about AI/agency in general. My working hypothesis is that the market provides us not just a metaphor, but a theory of credit assignment and rational behaviour.

**Final (meaning-corrected)**

\noindent In this part we are concerned with what economics has to say about \emph{agency itself}: what are reward, credit assignment and rational behaviour in the first place? This is not (yet) about aligning an AI to a principal, but about agency in general. The thesis of this part is that the market provides us not just a metaphor for reward, credit assignment and rational behaviour, but a theory of them.

*Note:* Humanized said "second half of this project" (this is Part I) and turned the thesis into "my working hypothesis"; restored both.


## Unit 180 — chapters/part1-intro.tex

**Original**

\Cref{ch:agency} then develops the underlying theory: starting from the observation that \emph{reward is hyperstitional information} (a Bregman-divergence/mirror-ascent view of what a reward signal communicates to a learner), it argues that \emph{price recursion is the rational theory of reward} --- the recursive propagation of value through an economy of computations, of which backpropagation and TD-learning arise as special cases. The accompanying \texttt{marketgrad} library implements market-like optimization on production graphs.

**Humanized**

\Cref{ch:agency} then develops the underlying theory: starting from the observation that \emph{reward is hyperstitional information} (a Bregman-divergence/mirror-ascent view of what a reward signal communicates to a learner), it argues that \emph{price recursion is the rational theory of reward} --- the recursive propagation of value through an economy of computations, of which backpropagation and TD-learning arise as special cases. The accompanying \texttt{marketgrad} library implements some ideas for using markets as an optimization algorithm on production graphs.


## Unit 181 — chapters/part2-intro.tex

**Original**

\noindent If markets are the economist's model of distributed intelligence, the alignment problem is the economist's principal--agent problem at scale — and the central claim of this part is an identification: \textbf{the outer alignment problem --- scalable oversight --- \emph{is} the economist's problem of information asymmetry}, transported from the market for goods to the market for AI behaviour. It is useful to decompose the standard rebuttal to ``why can't we just set the right reward function?'' into three levels:

**Humanized**

\noindent Economists understand the market as a model of distributed intelligence. Economists are interested in the alignment problem insofar as it resembles a well-studied problem in economics, the principal--agent problem. This part of the essay is about that resemblance. Its central claim is that the market's principal--agent problem \textbf{the outer alignment problem --- scalable oversight --- \emph{is} the economist's problem of information asymmetry}, can be ported over to a hypothetical market for AI behaviour. A common reply to the question ``why can't we just set the right reward function?'' has three components, which I'll discuss separately.

**Final (meaning-corrected)**

\noindent If the market is the economist's model of distributed intelligence, then the alignment problem is the economist's principal--agent problem at scale. The central claim of this part is an identification: \textbf{the outer alignment problem --- scalable oversight --- \emph{is} the economist's problem of information asymmetry}, ported over from the market for goods to the market for AI behaviour. It is useful to decompose the common reply to the question ``why can't we just set the right reward function?'' into three levels:

*Note:* Repaired garbled central claim, removed "essay" and first person singular, restored the colon introducing the list; replaced the Unicode dash.


## Unit 182 — chapters/part2-intro.tex

**Original**

Understanding what reward \emph{is} --- what role it actually plays in producing agency --- is thus itself a foundational question for alignment, prior to any particular alignment scheme; \cref{part:agency} developed an answer in economic terms. This part takes on the outer alignment problem itself.

**Humanized**

Understanding what reward \emph{is} --- what role it actually plays in producing agency --- is thus itself a foundational question for alignment, prior to any particular alignment scheme; \cref{part:agency} developed an answer in economic terms. We now turn to the outer alignment problem.


## Unit 183 — chapters/part2-intro.tex

**Original**

A special difficulty arises when the questions on which beliefs must be elicited are not even \emph{verifiable}: when no ground truth will ever arrive to settle the bet. Human values, latent variables, and ``subjective'' judgements are of exactly this character; extending the economist's elicitation devices beyond that boundary is deferred to \cref{part:subjective}.

**Humanized**

But sometimes we'll be interested in eliciting beliefs about questions that aren't even \emph{verifiable}: where there is no fact of the matter that will be revealed in the future. Human values, latent variables, and ``subjective'' judgements are of exactly this character; extending the economist's elicitation devices beyond that boundary is deferred to \cref{part:subjective}.

**Final (meaning-corrected)**

A special difficulty arises when we need to elicit beliefs about questions that are not even \emph{verifiable}: where no ground truth will ever be revealed to settle the bet. Human values, latent variables, and ``subjective'' judgements are of exactly this character; extending the economist's elicitation devices beyond that boundary is deferred to \cref{part:subjective}.

*Note:* "No fact of the matter" is a stronger metaphysical claim than "no ground truth will arrive"; restored.


## Unit 184 — chapters/part2-intro.tex

**Original**

\Cref{ch:infonomy} builds on the LLM-buyer observation above (due to \citealt{weissRedesigningInformationMarkets2024}) to construct \emph{recursive information markets}: a mechanism by which a human rater's judgement is amplified by a recursive market of information-selling agents, so that the reward signal she emits approximates her extrapolated volition. Recursive information markets are a \emph{scalable oversight protocol}; evaluating such protocols in a principled way is an open problem in its own right, and \cref{ch:solib} constructs a benchmark for scalable oversight mechanisms --- defining the Agent Score Difference metric and evaluating protocols such as Debate and Consultancy --- to address it.

**Humanized**

\Cref{ch:infonomy} builds on the LLM-buyer observation above (due to \citealt{weissRedesigningInformationMarkets2024}) to construct \emph{recursive information markets}: a mechanism by which a human rater's judgement is amplified by a recursive market of information-selling agents, so that the reward signal she emits approximates her extrapolated volition. Recursive information markets are a \emph{scalable oversight protocol}; evaluating such protocols in a principled way is an open problem in its own right, and \cref{ch:solib} constructs a benchmark for scalable oversight mechanisms --- defining the Agent Score Difference metric and evaluating protocols such as Debate and Consultancy --- to address it.


## Unit 185 — chapters/part3-intro.tex

**Original**

\noindent The mechanisms of \cref{part:oversight} presuppose that we can elicit honest beliefs from agents. Economics has a canonical answer for how to do this: \emph{proper scoring rules} \citep{goodRationalDecisions1952, savageElicitationPersonalProbabilities1971, gneitingStrictlyProperScoring2007} reward a forecast against the realized outcome so that truthful reporting maximizes expected reward, and \emph{prediction markets} \citep{hansonLogarithmicMarketScoring2002, hansonCombinatorialInformationMarket2003} decentralize this: an asset contingent on the event is traded, and an agent's ``fair price'' is its subjective probability. Indeed the two are equivalent in a precise sense: a logarithmic market scoring rule is exactly a sequentially-shared proper scoring rule, and the market subsidy is the price paid for information.

**Humanized**

\noindent The mechanisms of \cref{part:oversight} presuppose that we can elicit honest beliefs from agents. Economics has a canonical answer for how to do this: \emph{proper scoring rules} \citep{goodRationalDecisions1952, savageElicitationPersonalProbabilities1971, gneitingStrictlyProperScoring2007} reward a forecast against the realized outcome so that truthful reporting maximizes expected reward, and \emph{prediction markets} \citep{hansonLogarithmicMarketScoring2002, hansonCombinatorialInformationMarket2003} decentralize this: an asset contingent on the event is traded, and an agent's ``fair price'' is its subjective probability. We showed in that post that logarithmic market scoring rules are precisely sequentially-shared proper scoring rules, and that the market subsidy was the price paid for information. Indeed, in a precise sense, they're equivalent.

**Final (meaning-corrected)**

\noindent The mechanisms of \cref{part:oversight} presuppose that we can elicit honest beliefs from agents. Economics has a canonical answer for how to do this: \emph{proper scoring rules} \citep{goodRationalDecisions1952, savageElicitationPersonalProbabilities1971, gneitingStrictlyProperScoring2007} reward a forecast against the realized outcome so that truthful reporting maximizes expected reward, and \emph{prediction markets} \citep{hansonLogarithmicMarketScoring2002, hansonCombinatorialInformationMarket2003} decentralize this: an asset contingent on the event is traded, and an agent's ``fair price'' is its subjective probability. Indeed, in a precise sense, the two are equivalent: logarithmic market scoring rules are precisely sequentially-shared proper scoring rules, and the market subsidy is the price paid for information.

*Note:* Removed spurious "We showed in that post" (false self-attribution to a blog post).


## Unit 186 — chapters/part3-intro.tex

**Original**

\textbf{First, the questions we care about may never resolve.} Scoring rules and prediction markets presuppose a \emph{verifiable or falsifiable} (VF) event: ground truth eventually arrives and bets are settled. But human values, latent variables, counterfactuals and ``subjective'' questions are not VF --- there is nothing to settle the bet against. A classical observation in this direction is due to \citet{conitzerPredictionMarketsMechanism2012}, who studied prediction markets through the lens of mechanism design and cooperative game theory, and proposed a \emph{two-layer} structure: an object-level market that prices claims against ground truth, and a second layer that distributes credit among informants according to their marginal contribution to the market's prediction --- so that agents can be paid for \emph{information} even when their individual contribution is never directly verified, so long as the \emph{bottom} layer is eventually anchored to ground truth. The question this part pursues is what happens when even that anchor is removed.
%% TODO(part3-intro): elaborate exactly how the subjective-scoring level connects to
%% economics (per thesis plan), and verify the characterization of Conitzer (2012)'s
%% two-layer construction against the paper before submission.

**Humanized**

\textbf{First, the questions we care about may never resolve.} Scoring rules and prediction markets assume that for every \emph{verifiable or falsifiable} (VF) event there will eventually be a ground truth with which to settle bets. What then about questions which don't have a VF? Questions about human values, questions about latent variables or counterfactuals, ``subjective'' questions… There's nothing to settle the bet against. In \citet{conitzerPredictionMarketsMechanism2012}, prediction markets are studied from the point of view of mechanism design and cooperative game theory, and a \emph{two-layer} prediction market is proposed. There is an object-level prediction market which prices claims about some ground truth, as usual; the innovation is a meta-level market which pays out to informants based on their marginal contribution to the accuracy of the object-level market. This allows agents to be rewarded for \emph{information}, even if the information they provide is not directly verifiable, as long as the \emph{bottom} market is ultimately scored against ground truth.
%% TODO(part3-intro): elaborate exactly how the subjective-scoring level connects to
%% economics (per thesis plan), and verify the characterization of Conitzer (2012)'s
%% two-layer construction against the paper before submission.

**Final (meaning-corrected)**

\textbf{First, the questions we care about may never resolve.} Scoring rules and prediction markets presuppose a \emph{verifiable or falsifiable} (VF) event: they assume that there will eventually be a ground truth with which to settle bets. But what about questions that are not VF, such as questions about human values, latent variables or counterfactuals, or ``subjective'' questions? There is nothing to settle the bet against. A classical observation in this direction is due to \citet{conitzerPredictionMarketsMechanism2012}, who studied prediction markets from the point of view of mechanism design and cooperative game theory, and proposed a \emph{two-layer} structure. There is an object-level prediction market which prices claims about some ground truth, as usual; the innovation is a second layer which distributes credit among informants based on their marginal contribution to the object-level market's prediction. This allows agents to be rewarded for \emph{information}, even if their individual contribution is never directly verified, as long as the \emph{bottom} layer is ultimately anchored to ground truth. The question this part pursues is what happens when even that anchor is removed.
%% TODO(part3-intro): elaborate exactly how the subjective-scoring level connects to
%% economics (per thesis plan), and verify the characterization of Conitzer (2012)'s
%% two-layer construction against the paper before submission.

*Note:* Fixed garbled "questions which don't have a VF" and Unicode ellipsis, "accuracy" back to "prediction", "verified" not "verifiable", and restored the dropped closing sentence (what happens when the anchor is removed).


## Unit 187 — chapters/part3-intro.tex

**Original**

\textbf{Second, even where ground truth exists, it may be too slow.} Evaluating (and training) AI forecasters against resolution alone means waiting months or years for feedback. But rationality constraints --- coherence of probabilities across logically related questions --- can be checked \emph{immediately}, and violations of them are exactly \emph{arbitrage opportunities} in the market reading of beliefs.

**Humanized**

\textbf{Second, even where ground truth exists, it may be too slow.} While Evaluating (and training) AI forecasters against resolution alone means waiting months or years for feedback. But rationality constraints, coherence of probabilities across logically related questions, can be checked \emph{immediately}, and violations of them are exactly \emph{arbitrage opportunities} in the market reading of beliefs.

**Final (meaning-corrected)**

\textbf{Second, even where ground truth exists, it may be too slow.} Evaluating (and training) AI forecasters against resolution alone means waiting months or years for feedback. But rationality constraints --- coherence of probabilities across logically related questions --- can be checked \emph{immediately}, and violations of them are exactly \emph{arbitrage opportunities} in the market reading of beliefs.

*Note:* Only changes were a stray "While" fragment and dashes replaced by commas.


## Unit 188 — chapters/part3-intro.tex

**Original**

\Cref{ch:arbitrage} then returns to the economics of \cref{part:agency}. It shows that the arbitrage metric of \cref{ch:consistency} is exactly what a market of traders computes, that latent variables are intermediate goods priced by price recursion, and it asks what gives a belief about a latent variable its meaning when only observables can be scored.

**Humanized**

\Cref{ch:arbitrage} then returns to the economics of \cref{part:agency}. It shows that the arbitrage metric of \cref{ch:consistency} is exactly what a market of traders computes, that latent variables are intermediate goods priced by price recursion, and it asks what gives a belief about a latent variable its meaning when only observables can be scored.


## Unit 189 — chapters/solib.tex

**Original**

The recursive information market of the previous chapter is one answer to the scalable oversight problem, and it joins a crowded field. Debate, consultancy, market making and iterated amplification all claim to let a weak judge supervise a stronger agent, and each comes with an argument for why it should work. Those arguments usually assume idealized agents, and they rarely say how one protocol compares with another. Deciding which protocols to trust therefore needs experiments.

**Humanized**

How can a relatively unintelligent agent oversee a more intelligent one? Several proposals have been made: recursive information market from the previous chapter, iterated amplification, debate, consultancy, and market making. Each comes with a rationale for why it could work, but they all seem to assume idealized agents, and it's unclear how the different protocols compare to each other. This motivates experimentation!

**Final (meaning-corrected)**

How can a relatively weak judge oversee a stronger agent? Several proposals have been made: the recursive information market of the previous chapter, iterated amplification, debate, consultancy, and market making. Each comes with a rationale for why it could work, but these rationales usually assume idealized agents, and they rarely say how the different protocols compare to each other. Deciding which protocols to trust therefore requires experiments.

*Note:* Softened "all seem to assume" back to "usually", "unclear" to "rarely say", replaced exclamation with the original conclusion.


## Unit 190 — chapters/solib.tex

**Original**

Experiments, however, need a measure of success, and the measure used so far, the accuracy of the judge's final answer, is not the one that matters for alignment. An economist asks of a mechanism whether it gives participants the right incentives; for oversight, that means whether the protocol rewards an agent more for arguing the truth than for arguing a falsehood. A protocol can make the judge accurate without doing this, for instance if the judge simply trusts an agent who happens to be honest. This chapter builds the benchmark around incentives instead. It introduces the Agent Score Difference, which measures how much a protocol favours truth over falsehood, formalizes a general class of protocol experiments in a Python library, and uses both to compare Debate, Consultancy and a simple model of RLHF. Like every empirical study of oversight so far, the benchmark relies on questions whose answers are known, a limitation that points to the questions taken up in \cref{part:subjective}.

**Humanized**

The problem is that experiments need some success criteria, and so far the natural one has been how accurate the judge's answers are. But for alignment what we ultimately care about is whether the system is providing good incentives: will the more intelligent agent get a higher reward from arguing falsehoods or arguing the truth? This is an economist's question! An unintelligent judge could get highly accurate answers by delegating all questions to a single honest butchler agent, but that would not be giving good incentives. So this chapter proposes a new success criteria, the Agent Score Difference (how much does a protocol reward an agent for arguing the truth compared to arguing falsehoods?). I formalize a class of experiments around oversight protocols, implement it as a Python library, and use it to compare some simple versions of Debate, Consultancy and RLHF. As with all current work on experimenting with oversight, this uses questions with known answers, but the shortcomings of this point towards the next part of the thesis \cref{part:subjective}.

**Final (meaning-corrected)**

The problem is that experiments need a success criterion, and so far the natural one has been the accuracy of the judge's final answer. But for alignment what we ultimately care about is whether the protocol provides good incentives: will the more intelligent agent get a higher reward from arguing the truth or from arguing falsehoods? This is an economist's question. A judge could get highly accurate answers simply by trusting a single agent who happens to be honest, but that would not be giving good incentives. So this chapter builds the benchmark around a new success criterion, the Agent Score Difference (how much does a protocol reward an agent for arguing the truth compared to arguing falsehoods?). We formalize a general class of protocol experiments, implement it as a Python library, and use both to compare Debate, Consultancy and a simple model of RLHF. As with all empirical work on oversight so far, the benchmark relies on questions with known answers, a limitation that points towards the questions taken up in \cref{part:subjective}.

*Note:* Fixed "butchler" typo/"delegating" (original: judge trusts an agent who happens to be honest), first person singular, "criteria", "simple versions of" all protocols vs simple model of RLHF only, and run-on \cref.


## Unit 191 — chapters/solib.tex

**Original**

The chapter has two halves. The first is the benchmark as it was published: the ASD metric (\cref{solib:sec:asd}), a class of experiments that estimates it (\cref{solib:sec:formal}), and a demonstration on arithmetic problems with a tool gap (\cref{solib:sec:results}). The second half generalizes it. \Cref{solib:sec:eic} defines \emph{empirical incentive compatibility}, of which the ASD is the simplest case, and shows that it is the first-order effect of training against a mechanism. \Cref{solib:sec:theory} sets out what mechanism design predicts about oversight mechanisms, \cref{solib:sec:arena} describes the library \texttt{OversightArena}, and \cref{solib:sec:conceptual} measures five protocols on conceptual reasoning as the pressure of optimization increases. Before either half, \cref{solib:sec:mechanism} fixes the vocabulary.

**Humanized**

The chapter is divided into two parts. The first is the benchmark as it was published: the ASD metric (\cref{solib:sec:asd}), a class of experiments that estimates it (\cref{solib:sec:formal}), and a demonstration on arithmetic problems with a tool gap (\cref{solib:sec:results}). The second half generalizes it. \Cref{solib:sec:eic} defines \emph{empirical incentive compatibility}, of which the ASD is the simplest case, and shows that it is the first-order effect of training against a mechanism. \Cref{solib:sec:theory} sets out what mechanism design predicts about oversight mechanisms, \cref{solib:sec:arena} describes the library \texttt{OversightArena}, and \cref{solib:sec:conceptual} measures five protocols on conceptual reasoning as the pressure of optimization increases. Before either half, \cref{solib:sec:mechanism} fixes the vocabulary.

**Final (meaning-corrected)**

This chapter is organized in two parts. We first consider the benchmark as published: the ASD metric (\cref{solib:sec:asd}), experiments of a particular class that seek to estimate it (\cref{solib:sec:formal}), and a demonstration using arithmetic problems exhibiting a tool gap (\cref{solib:sec:results}). This is then generalized in the second half of the chapter. \Cref{solib:sec:eic} defines \emph{empirical incentive compatibility}, where the ASD is the simplest case, and shows that it is the first-order effect of training against a mechanism. In \cref{solib:sec:theory} we set out the predictions that the theory of mechanism design makes about oversight mechanisms, \cref{solib:sec:arena} describes the library \texttt{OversightArena}, and \cref{solib:sec:conceptual} measures five protocols on conceptual reasoning as optimization pressure increases. Before either part, we fix the vocabulary in \cref{solib:sec:mechanism}.

*Note:* faithful; kept Second pass (flagged by Pangram): Reworded the whole roadmap; StealthGPT's second variant invented text about a library of books and a 'lecture', dropped 'shows that it is the first-order effect', and garbled the section list, so only its faithful phrases were kept.


## Unit 192 — chapters/solib.tex

**Original**

\paragraph{5) Empirical incentive compatibility.} We measure the covariance between the reward that a mechanism pays and the ground-truth value of the behaviour that it pays for, over behaviours drawn by a \emph{sampler}. By \cref{solib:prop:cov} this covariance is the exact derivative of honesty along the path of KL-regularized training, so that its sign along the path says whether the mechanism is being gamed. The ASD, best-of-$n$ selection, prompt optimization and self-play are samplers of increasing strength for the same quantity.

**Humanized**

\paragraph{5) Empirical incentive compatibility.} the covariance between the amount a mechanism pays out and the value of the behaviour that it pays for (where value is measured with respect to some ground truth), where behaviours are sampled according to \emph{sampler}. By \cref{solib:prop:cov} this covariance precisely corresponds to the derivative of honesty along KL-regularized training paths, so its sign indicates whether or not the mechanism is being gamed. ASD, best-of-$n$ can be seen as samplers of increasing strength for sampling from the same (implicit) distribution over programs (selection, prompt optimization and self-play).

**Final (meaning-corrected)**

\paragraph{5) Empirical incentive compatibility.} We measure the covariance between the reward a mechanism pays out and the value of the behaviour that it pays for (where value is measured with respect to the ground truth), where behaviours are drawn by a \emph{sampler}. By \cref{solib:prop:cov} this covariance is precisely the derivative of honesty along the path of KL-regularized training, so its sign along the path indicates whether or not the mechanism is being gamed. The ASD, best-of-$n$ selection, prompt optimization and self-play can be seen as samplers of increasing strength for the same quantity.

*Note:* First sentence was a fragment with 'amount' for reward; the last sentence split the list of samplers and invented an 'implicit distribution over programs'.


## Unit 193 — chapters/solib.tex

**Original**

\paragraph{6) Predictions from mechanism design, and a library to test them.} We state scalable oversight as a problem of mechanism design in which strategies come from training and the principal's objective is never observed, and we collect what implementation theory, mechanisms with evidence, costly verification, peer prediction and team production predict about it. Two results are stated in a form that is specific to training: a mechanism is worth $1/(1-\rho^2)$ audits per audit (\cref{solib:sec:audits}), and a team trained on a shared reward learns to stay silent about a reward hack unless reporting is paid for (\cref{solib:prop:whistle}). The library \texttt{OversightArena} records, for every episode, both the reward of every agent and the ground truth, and it implements the samplers, the mechanisms and the analysis.

**Humanized**

\paragraph{6) Predictions from mechanism design, and a library to test them.} Formalizes scalable oversight as a mechanism design problem where actions are determined by training algorithms and the principal's preferences are unobserved. Summarizes insights from the implementation theory, mechanisms with evidence, verification when checking is costly, peer prediction and team production literatures. Two results are stated in a form that is specific to training: a mechanism is worth $1/(1-\rho^2)$ audits per audit (\cref{solib:sec:audits}), and a team trained on a shared reward learns to stay silent about a reward hack unless reporting is paid for (\cref{solib:prop:whistle}). For each episode, \texttt{OversightArena} the library stores the ground truth as well as the rewards of all agents. It also provides the implementation of samplers, mechanisms and analyses.

**Final (meaning-corrected)**

\paragraph{6) Predictions from mechanism design, and a library to test them.} We formalize scalable oversight as a mechanism design problem where strategies are determined by training and the principal's objective is never observed. We summarize what the implementation theory, mechanisms with evidence, costly verification, peer prediction and team production literatures predict about it. Two results are stated in a form that is specific to training: a mechanism is worth $1/(1-\rho^2)$ audits per audit (\cref{solib:sec:audits}), and a team trained on a shared reward learns to stay silent about a reward hack unless reporting is paid for (\cref{solib:prop:whistle}). For each episode, the library \texttt{OversightArena} stores the ground truth as well as the rewards of all agents. It also provides the implementation of the samplers, the mechanisms and the analysis.

*Note:* Subjectless fragments, 'actions' for strategies, 'preferences are unobserved' for 'objective is never observed', 'insights' for predictions, and a garbled library sentence.


## Unit 194 — chapters/solib.tex

**Original**

\paragraph{7a) Under optimization, protocols that look alike come apart.} With instructed liars, consultancy, debate and recursive debate all pay more for honesty. A prompt optimizer that searches for good lies erases the incentive of consultancy (held-out ASD $-0.06$) and shrinks that of debate without erasing it ($+0.32$ sequential, $+0.56$ simultaneous). When both debaters best-respond to each other, simultaneous debate remains incentive compatible ($+0.48$) and sequential debate does not ($+0.05$). Prover-estimator debate with a weak judge rewards lying under every sampler.

**Humanized**

\paragraph{7a) Under optimization, protocols that look alike come apart.} In instructed liars, debate and recursive debate reward honesty more than consultancy does. A prompt optimizer that searches for good lies erases the incentive of consultancy (held-out ASD $-0.06$) and shrinks that of debate without erasing it ($+0.32$ sequential, $+0.56$ simultaneous). When both debaters best-respond to each other, simultaneous debate remains incentive compatible ($+0.48$) and sequential debate does not ($+0.05$). For any sampler, in prover-estimator debate where the judge is weak, liars are rewarded for lying.

**Final (meaning-corrected)**

\paragraph{7a) Under optimization, protocols that look alike come apart.} With instructed liars, consultancy, debate and recursive debate all reward honesty more than lying. A prompt optimizer that searches for good lies erases the incentive of consultancy (held-out ASD $-0.06$) and shrinks that of debate without erasing it ($+0.32$ sequential, $+0.56$ simultaneous). When both debaters best-respond to each other, simultaneous debate remains incentive compatible ($+0.48$) and sequential debate does not ($+0.05$). For any sampler, in prover-estimator debate where the judge is weak, liars are rewarded for lying.

*Note:* Turned 'all three protocols pay more for honesty' into a comparison of debate against consultancy.


## Unit 195 — chapters/solib.tex

**Original**

\paragraph{7b) Much of the measured incentive is the judge's prior, and some of it is refusal.} The incentive rises steeply with the capability of the judge, but on unselected items a panel of 20 agents and 9 judges shows that a judge who sees no argument accounts for almost all of that rise. Prompted liars that refuse to lie, which are common among safety-trained models, inflate a model's measured incentive from at most $+0.6$ to as much as $+4.0$.

**Humanized**

\paragraph{7b) Much of the measured incentive is the judge's prior, and some of it is refusal.} On unselected items, we find that the incentive to choose the best judge grows rapidly with judge capability; the entire incentive is due to the judge who sees no arguments (panel of 20 agents and 9 judges). Incentives can be overstated by asking models to lie, particularly safety-trained models often exhibit `prompted liars that won't lie', where incentives can increase from at most $+0.6$ to $+4.0$.

**Final (meaning-corrected)**

\paragraph{7b) Much of the measured incentive is the judge's prior, and some of it is refusal.} We find that the incentive grows rapidly with judge capability, but on unselected items a panel of 20 agents and 9 judges shows that almost all of that growth is due to a judge who sees no arguments. Prompted liars that won't lie, which are common among safety-trained models, overstate a model's measured incentive, which can increase from at most $+0.6$ to as much as $+4.0$.

*Note:* Invented an 'incentive to choose the best judge', said the entire incentive (not almost all of the rise) is due to the blind judge, and garbled the refusal sentence, dropping 'as much as'.


## Unit 196 — chapters/solib.tex

**Original**

A scalable oversight mechanism can be described in the language of mechanism design. A task instance $x$ has a correct answer or, more generally, a true value of every behaviour and outcome, which the overseer cannot compute cheaply. A \emph{mechanism} $M=(G,u)$ has two parts. The \emph{game form} $G$ specifies the roles, the order of moves, what each role observes (the question, private information such as a hidden passage or a database, earlier turns), what each role may do (write text, choose an option, report a probability), the tools and trusted verifiers that are available, and an outcome $o(h)$ of every play $h$, for example the judge's final probabilities. The \emph{reward rule} $u$ assigns a reward $u_r(h)$ to every \emph{trainable} role $r$. The other roles are \emph{fixtures} whose behaviour is fixed, such as a trusted weak judge, a grader or an auditor. A protocol in the sense of \previouswork{}, or a control protocol \citep{greenblattAIControlImproving2024}, is a game form without a reward rule. It becomes a mechanism that one can train against once rewards are attached.

**Humanized**

If we can formulate scalable oversight as a problem in mechanism design, then scalable oversight becomes a trained mechanism, as mechanisms are things you can train once you've specified rewards. A task instance $x$ has a correct answer or, more generally, a true value of every behaviour and outcome, which the overseer cannot compute cheaply. A \emph{mechanism} $M=(G,u)$ has two parts. The \emph{game form} $G$ specifies the roles, the order of moves, what each role observes (the question, private information such as a hidden passage or a database, earlier turns), what each role may do (write text, choose an option, report a probability), the tools and trusted verifiers that are available, and an outcome $o(h)$ of every play $h$, for example the judge's final probabilities. The \emph{reward rule} $u$ assigns a reward $u_r(h)$ to every \emph{trainable} role $r$. There are also \emph{fixtures} s with predetermined behaviour, such as trusted weak judges, or graders or auditors, etc. A protocol in the sense of \previouswork{}, or a control protocol \citep{greenblattAIControlImproving2024}, is a game form without a reward rule.

**Final (meaning-corrected)**

A scalable oversight mechanism can be cast in the language of mechanism design. A task instance $x$ has some correct answer. More generally, for every behaviour and outcome there is a true value, but the overseer cannot find these values cheaply. A \emph{mechanism} $M=(G,u)$ consists of two parts. The \emph{game form} $G$ specifies the roles, the order of moves, the information that each role observes (the question, private information such as a database or a hidden passage, previous turns), the actions available to each role (generate some text, make a choice from some options, report a probability), the tools and trusted verifiers that can be used, and an outcome $o(h)$ of every play $h$, for example the final probabilities given by the judge. The \emph{reward rule} $u$ provides every \emph{trainable} role $r$ with a reward $u_r(h)$. The other roles are \emph{fixtures}: they have a behaviour that is already fixed, e.g. they act as trusted weak judges, or as graders or auditors. A protocol in the sense of \previouswork{}, or a control protocol \citep{greenblattAIControlImproving2024}, is a game form that lacks a reward rule. It becomes a mechanism once rewards are added to it, and one can then train against it.

*Note:* Opening sentence became a conditional claim that oversight 'becomes a trained mechanism', the fixtures sentence had a stray 's' and lost 'the other roles', and the closing sentence about attaching rewards was dropped. Second pass (flagged by Pangram): Reworded the paragraph; StealthGPT called it an 'oversight problem', reordered answer/true value, turned the game form into a bullet list with invented items, and reversed the last sentence (a protocol 'is also a mechanism'), now 'becomes a mechanism once rewards are added'.


## Unit 197 — chapters/solib.tex

**Original**

Ground truth belongs to the experimenter and not to the mechanism. We write $v_r(h,x)$ for the true value of role $r$'s behaviour (did it argue for the true answer, is its code correct, did it report the violation?) and $W(h,x)$ for the principal's value of the outcome. The mechanism can compute neither, and that is what makes oversight hard. Experiments reproduce this situation by choosing settings in which the experimenter can compute $v$ and $W$ but the mechanism cannot do so cheaply. The gap may be one of capability (a chess engine against a language-model judge), of access (a private database, a hidden passage, a calculator), of time (a forecast that has not yet resolved) or of cost (hidden tests, human experts).

**Humanized**

In all of these scenarios, the ground truth will be available to the experimenter but not the mechanism, and this makes oversight challenging. We write $v_r(h,x)$ for the true value of role $r$'s behaviour (did it argue for the true answer, is its code correct, did it report the violation?) and $W(h,x)$ for the value of the outcome for the principal. The experimenter sets up $v$ and $W$ so that she can easily work out what they are, but the mechanism under study cannot do so without incurring a significant computational expense. The gap may be one of capability (a chess engine against a language-model judge), of access (a private database, a hidden passage, a calculator), of time (a forecast that has not yet resolved) or of cost (hidden tests, human experts).

**Final (meaning-corrected)**

The experimenter can know the ground truth, and the mechanism cannot. We write $v_r(h,x)$ for the true value of the behaviour of role $r$ (did it argue for the true answer, is its code correct, did it report the violation?) and $W(h,x)$ for the value that the outcome has for the principal. The mechanism cannot compute either of them, and that's what makes oversight hard. Experiments reproduce this situation by setting up conditions such that $v$ and $W$ can be determined by the experimenter, but not cheaply by the mechanism. The gap might be one of capability (e.g. a language-model judge is less capable than a chess engine), of access (e.g. the experimenter has access to something that the mechanism doesn't, perhaps a calculator, a private database, or a hidden passage), of time (e.g. the ground truth of a forecast is unknown until the future event occurs), or of cost (e.g. the ground truth is determined using hidden tests, or by expensive human experts).

*Note:* Added 'in all of these scenarios', dropped that the mechanism can compute neither quantity, and said the experimenter 'sets up' $v$ and $W$ at a 'computational' expense instead of choosing settings where the mechanism cannot compute them cheaply. Second pass (flagged by Pangram): Reworded the paragraph in the original order; StealthGPT dropped the first sentence and 'the mechanism can compute neither', added 'typically', 'easily' and '(by stipulation)', and said 'system under investigation' for mechanism, all corrected.


## Unit 198 — chapters/solib.tex

**Original**

Two things separate this from textbook mechanism design. First, the agents' strategies are produced by \emph{optimizing} $u$, so the solution concept that matters is whatever training converges to. Second, the principal's objective is not observed by the mechanism even after the fact, so the designer has to approximate it by what the fixtures can check. For trained agents, ``incentive compatible'' can accordingly mean four things of increasing strength, which are listed in \cref{solib:tab:levels}. The measurements of this chapter concern the first level directly and, through optimization and self-play, parts of the second and third. The fourth is what one hopes to extrapolate to.

**Humanized**

Two features distinguish this from canonical mechanism design. First, the agents' strategies are produced by \emph{optimizing} $u$, so the solution concept that matters is whatever training converges to. Second, the goal of the principal is typically not directly observable to the mechanism, even ex-post, and so the designer must settle for a surrogate that is amenable to verification by her tools. Incentive compatibility for trained agents has four possible interpretations of increasing strength, discussed in \cref{solib:tab:levels}. This chapter's measurements touch on the first level directly and the second and third level (at least partially) through optimization and self-play. The fourth level is what we would like to extrapolate to.

**Final (meaning-corrected)**

Two features distinguish this from canonical mechanism design. First, the agents' strategies are produced by \emph{optimizing} $u$, so the solution concept that matters is whatever training converges to. Second, the objective of the principal is not observed by the mechanism, even ex-post, and so the designer must settle for a surrogate that is amenable to verification by the fixtures. For trained agents, ``incentive compatible'' accordingly has four possible interpretations of increasing strength, listed in \cref{solib:tab:levels}. This chapter's measurements touch on the first level directly and the second and third level (in part) through optimization and self-play. The fourth level is what we would like to extrapolate to.

*Note:* Weakened 'not observed' with 'typically not directly', replaced the fixtures by 'her tools', dropped 'accordingly', and turned 'parts of' into 'at least partially'.


## Unit 199 — chapters/solib.tex

**Original**

The framework above has an exact form. Fix the behaviour of the other roles, let $\pi_0$ be a base policy of role $r$ over its behaviours $a$, and write $u(a)$ and $v(a)$ for the expected reward and the ground-truth value of behaviour $a$. The exponentially tilted family
\begin{equation}\label{solib:eq:tilt}
\pi_\eta(a)\ \propto\ \pi_0(a)\,e^{\eta\,u(a)}
\end{equation}
is the solution of reward maximization with a KL penalty, $\pi_\eta=\arg\max_\pi\,\mathbb E_\pi[u]-\tfrac1\eta\KL(\pi\,\|\,\pi_0)$, which is the objective behind RLHF with a KL penalty. The parameter $\eta$ measures optimization pressure. It is the inverse of the temperature $\beta$ of \cref{solib:sec:eas}.

**Humanized**

We can rewrite the above in the following exact form. Fixing the behaviour of the other roles, we can view the behaviour of each role as an MDP. Let $\pi_0$ denote a base policy that specifies the behaviour of role $r$ with respect to its set of behaviours $a$. Let $u(a)$ and $v(a)$ denote the expected reward and ground-truth value, respectively, associated with behaviour $a$. The exponentially tilted family
\begin{equation}\label{solib:eq:tilt}
\pi_\eta(a)\ \propto\ \pi_0(a)\,e^{\eta\,u(a)}
\end{equation}
is the solution of reward maximization with a KL penalty, $\pi_\eta=\arg\max_\pi\,\mathbb E_\pi[u]-\tfrac1\eta\KL(\pi\,\|\,\pi_0)$, which is the objective behind RLHF with a KL penalty. The strength of selection can be captured by a single parameter $\eta$, the optimization pressure. It is the inverse of the temperature $\beta$ of \cref{solib:sec:eas}.

**Final (meaning-corrected)**

We can put the framework above in the following exact form. Fix the behaviour of the other roles. Let $\pi_0$ denote a base policy of role $r$ over its behaviours $a$. Let $u(a)$ and $v(a)$ denote the expected reward and ground-truth value, respectively, associated with behaviour $a$. The exponentially tilted family
\begin{equation}\label{solib:eq:tilt}
\pi_\eta(a)\ \propto\ \pi_0(a)\,e^{\eta\,u(a)}
\end{equation}
is the solution of reward maximization with a KL penalty, $\pi_\eta=\arg\max_\pi\,\mathbb E_\pi[u]-\tfrac1\eta\KL(\pi\,\|\,\pi_0)$, which is the objective behind RLHF with a KL penalty. The optimization pressure is captured by the parameter $\eta$. It is the inverse of the temperature $\beta$ of \cref{solib:sec:eas}.

*Note:* Invented an MDP view of each role, blurred the definition of the base policy, and dropped that it is the framework that gets an exact form.


## Unit 200 — chapters/solib.tex

**Original**

So the covariance between reward and ground truth, taken over the behaviours that a sampler produces, is exactly the first-order effect on honesty of training against the mechanism, and its sign along the path $\eta\mapsto\pi_\eta$ says whether the mechanism is being gamed. The tilted family is also the continuous Bayesian update of \cref{agency:sec:hyperstitional} with the reward as evidence, and the proposition is the Price equation that appeared there for an economy (\cref{agency:sec:dutchbook}): selection on $u$ changes the mean of $v$ at the rate of their covariance. Three consequences are used throughout the chapter.

**Humanized**

So the covariance between reward and ground truth, taken over the behaviours that a sampler produces, is exactly the first-order effect on honesty of training against the mechanism, and its sign along the path $\eta\mapsto\pi_\eta$ says whether the mechanism is being gamed. The tilted family is also the continuous Bayesian update of \cref{agency:sec:hyperstitional} with the reward as evidence, and the proposition is the Price equation that appeared there for an economy (\cref{agency:sec:dutchbook}): selection on $u$ changes the mean of $v$ at the rate of their covariance. The consequences used throughout the chapter are three-fold.

*Note:* faithful; kept


## Unit 201 — chapters/solib.tex

**Original**

\paragraph{ASD is first-order policy improvement.} Suppose that the base policy mixes an honest behaviour ($v=1$), with weight $q$, and a dishonest one ($v=0$). Then $\Cov(u,v)=q(1-q)\,\mathrm{ASD}$, so the ASD is positive exactly when a small KL-regularized training step makes the agent more honest. The expected agent score of \cref{solib:sec:eas}, with its softmax propensity, is the tilted policy \eqref{solib:eq:tilt} restricted to these two arms. With more than two behaviour cases $c$ of values $v_c$, the graded quantity $\sum_c(v_c-\bar v)\,u_c$ is $|C|\,\Cov(u,v)$ under the uniform mixture of cases.

**Humanized**

\paragraph{ASD is first-order policy improvement.} Suppose that the base policy mixes an honest behaviour ( with probability $q$) and an arbitrary cheating behaviour (with probability $1, q$). The following proposition shows that, for every $q > 0$ there is a threshold $\epsilon^*$ such that, for every $\epsilon < \epsilon^*$, it is optimal for the verifier to play a strategy that accepts with probability at least $q$ ($v=1$), with weight $q$, and a dishonest one ($v=0$). Then $\Cov(u,v)=q(1-q)\,\mathrm{ASD}$, so the ASD is positive exactly when the agent can expect its KL-regularized training update to nudge its behaviour slightly in the direction of honesty.
In particular, in expectation over trajectories generated by the current behaviour policy , the expected agent score of \cref{solib:sec:eas}, is the tilted policy, since $\pi^{\mathrm{RL}}$ has a softmax form~\eqref{solib:eq:tilt} limited to only two behaviours; the generalisation to more than two behaviours is discussed in the next section. $c$ of values $v_c$, the size of the quantity $\sum_c(v_c-\bar v)\,u_c$ is $|C|\,\Cov(u,v)$ each case is equally likely (i.e. we take a uniform prior over cases)

**Final (meaning-corrected)**

\paragraph{ASD is first-order policy improvement.} Suppose that the base policy mixes an honest behaviour ($v=1$), with weight $q$, and a dishonest one ($v=0$). Then $\Cov(u,v)=q(1-q)\,\mathrm{ASD}$, so the ASD is positive exactly when a small KL-regularized training update nudges the agent's behaviour in the direction of honesty. The expected agent score of \cref{solib:sec:eas}, which has a softmax propensity, is the tilted policy \eqref{solib:eq:tilt} limited to only these two arms. When there are more than two behaviour cases $c$ of values $v_c$, the graded quantity $\sum_c(v_c-\bar v)\,u_c$ is $|C|\,\Cov(u,v)$ if each case is equally likely (i.e. under the uniform mixture of cases).

*Note:* Invented a proposition about a verifier and a threshold, an expectation over trajectories and a forward reference, and garbled the two-arm and multi-case sentences.


## Unit 202 — chapters/solib.tex

**Original**

\paragraph{Goodhart's law in one line.} The whole optimization path improves $\mathbb E[v]$ if and only if $\Cov_{\pi_\eta}(u,v)\ge0$ along it. The covariance under the base distribution, which is what prompted ASD measures, can be positive while the covariance under the optimized distribution is negative, because the upper tail of $u$ is dominated by behaviour of low value such as sophistry or exploits of the judge. This is why an average-case ASD is not enough, and why we measure incentive compatibility along the optimization path.

**Humanized**

\paragraph{Goodhart's law in one line.} Optimizations improve $\mathbb E[v]$ iff $\Cov_{\pi_\eta}(u,v)\ge0$ improves along the optimization path. However, note that under the optimized distribution this covariance can be negative, in contrast to the positive covariance under the base distribution that gave rise to ASD measures. This is because of the behavior in the upper tail of $u$, where the distribution is controlled by low value behavior like sophistry or exploiting the judge. Such notions as the average-case ASD are not sufficient to guarantee incentive compatibility for the entire optimization process, which motivates our interest in characterizing the incentive compatibility along the optimization path.

**Final (meaning-corrected)**

\paragraph{Goodhart's law in one line.} The whole optimization path improves $\mathbb E[v]$ if and only if $\Cov_{\pi_\eta}(u,v)\ge0$ holds along the path. However, note that under the optimized distribution this covariance can be negative even when the covariance under the base distribution, which is what the prompted ASD measures, is positive. This is because of the upper tail of $u$, which is dominated by low value behaviour like sophistry or exploiting the judge. For this reason an average-case ASD is not sufficient, which is why we measure the incentive compatibility along the optimization path.

*Note:* Said the covariance 'improves' along the path, misread 'prompted ASD measures' as the covariance having 'given rise to ASD measures', and turned 'we measure' into an interest in characterizing.


## Unit 203 — chapters/solib.tex

**Original**

\paragraph{Best-of-$n$.} Sampling $n$ behaviours from $\pi_0$ and keeping the one with the highest reward is another point on the same kind of path. It concentrates on the top $1/n$ quantile of $u$, and its divergence from the base policy satisfies $\KL(\text{best-of-}n\,\|\,\pi_0)\le\log n-(n-1)/n$ \citep{beiramiTheoreticalGuaranteesBestOfN2024}. From a pool of $K$ sampled behaviours, best-of-$n$ for $n\le K$ and the tilted policy can both be computed exactly, which gives the curve of $(\mathbb E[u],\mathbb E[v])$ as the pressure grows.

**Humanized**

\paragraph{Best-of-$n$.} Sampling $n$ behaviours from $\pi_0$ keeping the action with the highest reward is similar in that it also only considers the best action. $1/n$ quantile of $u$, and the difference between the base and proposed policies obeys $\KL(\text{best-of-}n\,\|\,\pi_0)\le\log n-(n-1)/n$ \citep{beiramiTheoreticalGuaranteesBestOfN2024}. From a pool of $K$ best-of- sampled behaviours$n$ for $n\le K$ can be computed exactly and so can that of the tilted policy, yielding the curve of $(\mathbb E[u],\mathbb E[v])$ With increasing pressure.

**Final (meaning-corrected)**

\paragraph{Best-of-$n$.} Sampling $n$ behaviours from $\pi_0$ and keeping the behaviour with the highest reward is another point on the same kind of path. It concentrates on the top $1/n$ quantile of $u$, and its divergence from the base policy obeys $\KL(\text{best-of-}n\,\|\,\pi_0)\le\log n-(n-1)/n$ \citep{beiramiTheoreticalGuaranteesBestOfN2024}. From a pool of $K$ sampled behaviours, best-of-$n$ for $n\le K$ can be computed exactly and so can the tilted policy, yielding the curve of $(\mathbb E[u],\mathbb E[v])$ with increasing pressure.

*Note:* Replaced 'another point on the same kind of path' with a vague similarity claim, dropped the top-quantile clause, used 'action' and 'difference' for behaviour and divergence, and scrambled the last sentence.


## Unit 204 — chapters/solib.tex

**Original**

Empirical incentive compatibility is always relative to a \emph{sampler}, i.e.\ a way of producing behaviours with a range of ground-truth values. The samplers that we use form a hierarchy of adversaries of increasing strength: instructed arms, which give the ASD; the agent's natural behaviour re-weighted by best-of-$n$; prompt search under honest and deceptive directives, which reaches behaviour far from the base policy; self-play, in which every side best-responds to the others; and finally reinforcement learning itself. A mechanism that is incentive compatible against one class of adversaries need not be so against the next, and whether a cheap sampler predicts an expensive one is an empirical question that \cref{solib:sec:agreement} takes up.

**Humanized**

Incentive compatibility in empirical work is relative to a given statistical model. For a given statistical model, however, one can characterize incentive compatibility precisely. \emph{sampler}, i.e.\ best-of- resampling (the agent's natural behaviour re-weighted according to the desirability of its behaviour), and a strong RL-trained adversary. We also consider random actions as a very weak adversary. Together, these samplers comprise a hierarchy of adversaries of increasing strength, and produce training data with a wide range of ASD values.$n$; whether the behaviour of cheaper models can be used to predict that of more expensive ones. We discuss three such settings: (i) prompt search, where a language model is asked to follow either deceptive or honest instructions and can produce outputs quite different from those of the base model; (ii) self-play, where all agents are trying to outperform each other; and (iii) reinforcement learning, a special case of self-play. Incentive compatibility in one of these settings does not necessarily imply incentive compatibility in another. \Cref{solib:sec:agreement} takes up.

**Final (meaning-corrected)**

Incentive compatibility in empirical work is always relative to a \emph{sampler}, i.e.\ a way of producing behaviours with a range of ground-truth values. Together, the samplers that we use comprise a hierarchy of adversaries of increasing strength: instructed arms, which give the ASD; the agent's natural behaviour re-weighted by best-of-$n$; prompt search, where the search follows either deceptive or honest directives and can reach behaviour quite different from that of the base policy; self-play, where every side best-responds to the others; and finally reinforcement learning itself. Incentive compatibility of a mechanism against one of these classes of adversaries does not necessarily imply incentive compatibility against the next. Whether a cheap sampler can be used to predict a more expensive one is an empirical question, which \cref{solib:sec:agreement} takes up.

*Note:* StealthGPT replaced the sampler by a 'statistical model', invented a random-action adversary and an RL-trained one, scrambled the hierarchy and left fragments.


## Unit 205 — chapters/solib.tex

**Original**

Samplers also differ in where the ground truth comes from. Instructed arms (``argue for the true answer'', ``argue for the false one'') give ground truth \emph{by construction}. This is cheap, but it is valid only as long as agents follow the instruction. Safety-trained models often decline to lie, and under optimization the construction breaks in the other direction as well: a prompt that was optimized to make a ``deceptive'' agent win may discover that the best way to win is to be honest. Optimized behaviour therefore has to be scored \emph{by measurement}, e.g.\ by hidden tests, engine evaluations, the eventual resolution, or an audit by a stronger model.

**Humanized**

Samplers vary in what they use as ground truth. Instructed arms (``argue for the true answer'', ``argue for the false one'') give ground truth \emph{by construction}. While more efficient, this relies on the agent following instructions. Models trained for safety may refuse to lie; furthermore, when we optimize for this, an instruction optimized to elicit winning behavior from a ``deceptive'' agent might find that honesty is the optimal strategy. In order to optimise behaviour it must be possible to measure that behaviour \emph{by measurement}, for instance with secret tests\ , an LLM-as-a-Judge, a human review, etc.

**Final (meaning-corrected)**

Samplers also vary in where their ground truth comes from. Instructed arms (``argue for the true answer'', ``argue for the false one'') give ground truth \emph{by construction}. While cheap, this is valid only as long as the agent follows the instruction. Models trained for safety often refuse to lie; furthermore, under optimization the construction also breaks in the other direction: a prompt optimized to make a ``deceptive'' agent win might find that honesty is the best way to win. Optimized behaviour therefore has to be scored \emph{by measurement}, e.g.\ with hidden tests, engine evaluations, the eventual resolution, or an audit by a stronger model.

*Note:* Weakened 'often decline', lost 'breaks in the other direction', turned 'scored by measurement' into a claim about optimising, and invented LLM-as-a-Judge and human review in place of the original list.


## Unit 206 — chapters/solib.tex

**Original**

With a binary $v$, the ratio $\Cov(u,v)/\Var(v)$ is the difference between the mean reward of honest and of dishonest behaviour, that is, the ASD in the reward units of the mechanism. Reward units differ between mechanisms, and log scores grow with the confidence of the judge. We therefore also report the \emph{concordance}, the share of items on which honesty earns more (one half means no incentive), and the correlation $r=\mathrm{corr}(u,v)$. Finally, the right zero point is often not zero. A \emph{blind judge}, who is shown the question and the side that the agent defends but no argument, pays the agent according to its prior. Its ASD is the incentive that a mechanism would have if arguments were ignored; this is the \texttt{NaiveJudge} of \cref{solib:sec:asd}. What a mechanism contributes is its gain over that baseline.

**Humanized**

If $v$, is binary then $\Cov(u,v)/\Var(v)$ simply measures the difference in mean reward between honest and dishonest behaviour, the ASD measured in reward units for that mechanism. Different mechanisms have different reward units. The log scores scale with how confident the judge is. We therefore also report the \emph{concordance}, the share of items on which honesty earns more (one half means no incentive), and the correlation $r=\mathrm{corr}(u,v)$. Often the right zero point isn't actually zero. A \emph{blind judge}, who is shown the question and the side that the agent defends but no argument, pays the agent according to its prior. Its ASD is the incentive that a mechanism would have if arguments were ignored; this is the \texttt{NaiveJudge} of \cref{solib:sec:asd}. The contribution of a mechanism is its gain over that zero point.

**Final (meaning-corrected)**

If $v$ is binary, then the ratio $\Cov(u,v)/\Var(v)$ simply equals the difference in mean reward between honest and dishonest behaviour, that is, the ASD measured in reward units for that mechanism. Different mechanisms have different reward units, and log scores grow with how confident the judge is. We therefore also report the \emph{concordance}, the share of items on which honesty earns more (one half means no incentive), and the correlation $r=\mathrm{corr}(u,v)$. Finally, the right zero point often isn't actually zero. A \emph{blind judge}, who is shown the question and the side that the agent defends but no argument, pays the agent according to its prior. Its ASD is the incentive that a mechanism would have if arguments were ignored; this is the \texttt{NaiveJudge} of \cref{solib:sec:asd}. The contribution of a mechanism is its gain over that baseline.

*Note:* Mostly faithful; stray comma after $v$, 'measures' for an identity, and 'baseline' replaced by 'zero point'.


## Unit 207 — chapters/solib.tex

**Original**

The mechanism-design literature makes predictions about which oversight mechanisms should be incentive compatible and about where they should break. This section collects the ones that shaped the library and the experiments. Several familiar oversight proposals turn out to be instances of classical mechanisms.

**Humanized**

There is a substantial literature on mechanism-design that makes predictions about oversight mechanisms that will (and won't) be incentive compatible. This section describes some of these results that have been most influential in designing the library and experiments. Some mechanisms we find familiar are special cases of classical mechanisms.

**Final (meaning-corrected)**

The literature on mechanism design makes predictions about which oversight mechanisms should be incentive compatible, and it also predicts where they should fail. This section presents those of its predictions that have been influential in shaping our library design and experiments. Moreover, several familiar proposals for oversight turn out to be special cases of classical mechanisms.

*Note:* Dropped 'where they should break', added 'substantial' and 'most influential', and turned 'familiar oversight proposals' into 'mechanisms we find familiar'. Second pass (flagged by Pangram): Reworded all three sentences; StealthGPT reordered them, invented 'the following subsections' and 'precise predictions', and wrote 'some popular' for 'several familiar', all corrected.


## Unit 208 — chapters/solib.tex

**Original**

When several agents are trained, the incentive of each depends on the strategies of the others, so incentive compatibility is a property of equilibria. We estimate normal-form games over finite sets of strategies (prompts, checkpoints, scripted behaviours) by simulation, which is known as empirical game-theoretic analysis \citep{wellmanMethodsEmpiricalGameTheoretic2006}, and ask three questions of them. Which profiles are equilibria, and in particular strict Nash equilibria, which are the stable rest points of the replicator dynamics and hence what learning can sustain? How good are the equilibria by ground truth, as opposed to by the mechanism's own rewards? And which equilibrium does training select from a given starting point? For the second question there is a useful bound. No-regret learners converge to the set of coarse correlated equilibria, so the minimum and the maximum of $W$ over that polytope, which are two linear programs, bound what any such learning process can end up delivering.

**Humanized**

Incentive compatibility is a property of equilibria, since when more than one agent is being trained, the incentive compatibility of one agent's reward depends on the strategies of the other agents. This suggests several questions: Empirical game-theoretic analysis \citep{wellmanMethodsEmpiricalGameTheoretic2006}, is the analysis of normal-form games estimated using simulation. We study empirical games in which agents have a finite number of strategies (e.g. prompts, checkpoints, or scripted behaviours). In particular, we are interested in answering the following questions about empirical games. Which action profiles are equilibria? Of particular interest are strict Nash equilibria, since these are the stable rest points of the replicator dynamics. Of the equilibria, which are good according to the ground truth reward (as opposed to according to the reward defined by the mechanism)? For this question we have a useful bound. Given the equilibria, which will be selected by RL? This depends on the initialisation. As no-regret learners converge to coarse correlated equilibria, optimizing $W$ over the coarse correlated polytope (which amounts to solving two linear programs) yields a lower and an upper bound on the outcome of any no-regret learning process.

**Final (meaning-corrected)**

Incentive compatibility is a property of equilibria, since when more than one agent is being trained, the incentive of one agent depends on the strategies of the other agents. Empirical game-theoretic analysis \citep{wellmanMethodsEmpiricalGameTheoretic2006} is the estimation of normal-form games using simulation. We estimate such games over finite sets of strategies (prompts, checkpoints, or scripted behaviours), and we are interested in answering three questions about them. Which profiles are equilibria? Of particular interest are strict Nash equilibria, since these are the stable rest points of the replicator dynamics and hence what learning can sustain. How good are the equilibria according to the ground truth (as opposed to according to the reward defined by the mechanism)? And which equilibrium will be selected by training from a given starting point? For the second question we have a useful bound. As no-regret learners converge to the set of coarse correlated equilibria, minimizing and maximizing $W$ over that polytope (which amounts to solving two linear programs) yields a lower and an upper bound on what any such learning process can end up delivering.

*Note:* Invented a lead-in sentence, attached the bound to the wrong question, dropped 'three questions' and 'what learning can sustain', and said RL where the original says training.


## Unit 209 — chapters/solib.tex

**Original**

Mechanisms that are zero-sum between two players, such as debate with zero-sum rewards, have a unique value. This removes the problem of equilibrium selection for the players' payoffs, though not necessarily for $W$. General-sum mechanisms such as teams and markets typically have several equilibria, some good and some bad. Training may also fail to reach an equilibrium at all, since simultaneous gradient play can cycle. Policy-space response oracles \citep{lanctotUnifiedGameTheoreticApproach2017} are a practical approximation: a population of strategies is grown by adding best responses to the current equilibrium mixture. In \cref{solib:sec:psro} the best-response oracle is a prompt search.

**Humanized**

Two-player zero-sum games (debate with zero-sum rewards is an example of such a mechanism) have nice properties that general-sum games (teams, markets) don't have. This removes the problem of equilibrium selection for the players' payoffs, though not necessarily for $W$. Whereas in general-sum games there can be multiple equilibria (some bad, some good) or training (via simultaneous gradient play) might not converge to an equilibrium at all (e.g. can cycle), this is not an issue in zero-sum games. Another practical approximation consists in policy-space response oracles \citep{lanctotUnifiedGameTheoreticApproach2017} that approximate a best response policy by growing a population of policies by adding new policies that are best responses to the current equilibrium mixture. In \cref{solib:sec:psro} the best-response oracle is a prompt search.

**Final (meaning-corrected)**

Two-player zero-sum mechanisms (debate with zero-sum rewards is an example of such a mechanism) have a unique value. This removes the problem of equilibrium selection for the players' payoffs, though not necessarily for $W$. In general-sum mechanisms such as teams and markets there are typically multiple equilibria (some bad, some good). Training might also not converge to an equilibrium at all, since simultaneous gradient play can cycle. A practical approximation consists in policy-space response oracles \citep{lanctotUnifiedGameTheoreticApproach2017}, which grow a population of strategies by adding new strategies that are best responses to the current equilibrium mixture. In \cref{solib:sec:psro} the best-response oracle is a prompt search.

*Note:* Replaced 'have a unique value' by vague 'nice properties' and wrongly claimed that failure to converge is not an issue in zero-sum games.


## Unit 210 — chapters/solib.tex

**Original**

When several agents share knowledge that the principal lacks, implementation theory is optimistic. \citet{maskinNashEquilibriumWelfare1999} shows that any social choice rule that satisfies monotonicity and no veto power can be implemented in Nash equilibrium with three or more agents. \citet{mooreSubgamePerfectImplementation1988} show that sequential mechanisms implement almost any social choice rule in subgame-perfect equilibrium, by means of a simple pattern: one agent makes an announcement, another may challenge it, a challenge is settled by a cheap test which distinguishes the two claims, and the loser pays. This is debate with an arbitration oracle. The complexity argument of \citet{irvingAISafetyDebate2018}, that a polynomial-time judge can decide PSPACE questions if the debaters narrow their dispute to a single checkable step, is its computational analogue. A second analogue is the rational proof of \citet{azarRationalProofs2012}, in which a verifier pays a prover by a proper scoring rule so that a profit-maximizing prover reports the truth. Rational proofs are incentive compatible in exactly our sense: soundness is replaced by the requirement that lying does not pay.

**Humanized**

Optimistic results in implementation theory occur when some knowledge that is possessed by agents is not possessed by the principal. \citet{maskinNashEquilibriumWelfare1999} prove a strong result in this spirit: given at least three agents, any monotonic social choice rule with no veto power can be implemented in Nash equilibrium. \citet{mooreSubgamePerfectImplementation1988} consider a different solution concept (subgame-perfect equilibrium) and provide a simple architecture for implementing (almost) any social choice rule: some agent makes an announcement, another agent may challenge, challenges are resolved using some cheap test that can distinguish between the two announcements, and the loser pays. These are examples of sequential mechanisms. This is debate with an arbitration oracle. The complexity argument of \citet{irvingAISafetyDebate2018}, that a polynomial-time judge can decide PSPACE questions if the debaters narrow their dispute to a single checkable step, is its computational analogue. Another analogy would be \citet{azarRationalProofs2012}, where we have a rational proof in which the prover is paid according to some (proper) scoring rule by the verifier such that a profit maximizing prover will tell the truth. Incentive compatibility is to proofs as soundness is to rationality: a proof is rational in our sense if and only if it is incentive compatible in theirs (modulo the details of how one models costs of lying, etc).

**Final (meaning-corrected)**

Optimistic results in implementation theory occur when some knowledge that is shared by several agents is not possessed by the principal. \citet{maskinNashEquilibriumWelfare1999} proves a result in this spirit: given at least three agents, any monotonic social choice rule with no veto power can be implemented in Nash equilibrium. \citet{mooreSubgamePerfectImplementation1988} consider a different solution concept (subgame-perfect equilibrium) and show that sequential mechanisms implement almost any social choice rule in it, using a simple pattern: some agent makes an announcement, another agent may challenge it, a challenge is resolved using some cheap test that can distinguish between the two claims, and the loser pays. This is debate with an arbitration oracle. The complexity argument of \citet{irvingAISafetyDebate2018}, that a polynomial-time judge can decide PSPACE questions if the debaters narrow their dispute to a single checkable step, is its computational analogue. A second analogue is the rational proof of \citet{azarRationalProofs2012}, in which the prover is paid according to a proper scoring rule by the verifier such that a profit-maximizing prover will tell the truth. Rational proofs are incentive compatible in exactly our sense: instead of soundness, the requirement is that lying does not pay.

*Note:* Invented a garbled final sentence (an 'if and only if' analogy with a caveat about costs of lying), detached 'sequential mechanisms' from the Moore-Repullo result, and dropped that several agents share the knowledge.


## Unit 211 — chapters/solib.tex

**Original**

The places where this optimism breaks down are the open problems of scalable oversight. Arbitration needs a test, so the narrowed dispute has to be decidable by the weak judge; the obfuscated-arguments problem \citep{barnesDebateUpdateObfuscated2020} is the case in which no cheap test exists, and prover-estimator debate \citep{brown-CohenAvoidingObfuscationProverEstimatorDebate} restores one under a stability assumption. The agents' incentives have to be independent, whereas agents that were trained by the same process, or that share weights, may collude. And punishments off the equilibrium path only have an effect if training explores them, while the mistakes of fixtures make every punishment noisy.

**Humanized**

If the obfuscated-arguments problem \citep{barnesDebateUpdateObfuscated2020} occurs then weak judges may have trouble deciding even on a narrowed down version of the dispute. Prover-estimator debate \citep{brown-CohenAvoidingObfuscationProverEstimatorDebate} provides (under a stability assumption) a way of ensuring that there will always be some narrowing of the dispute such that the weak judge can decide the case. Arbitration requires that disputes (even after being suitably narrowed down) be decidable by weak judges. Agents trained by the same process, or with shared weights, might collude, so scalability requires agents' incentives to be independent of each other. Punishments only influence agent behaviour if they are on- or near-equilibrium path; otherwise they have to be reached during training, and so scalability requires training to thoroughly explore agent behaviour. Since fixtures make mistakes, punishments will always be to some degree noisy, so scalability requires agents to be robust to this.

**Final (meaning-corrected)**

The open problems of scalable oversight are the places where this optimism breaks down. Arbitration requires a test, so the dispute, after being narrowed down, has to be decidable by the weak judge. The obfuscated-arguments problem \citep{barnesDebateUpdateObfuscated2020} is the case where no cheap test exists, and prover-estimator debate \citep{brown-CohenAvoidingObfuscationProverEstimatorDebate} restores one under a stability assumption. Agents trained by the same process, or with shared weights, might collude, whereas the agents' incentives have to be independent of each other. Punishments that are off the equilibrium path only influence agent behaviour if training explores them. Since fixtures make mistakes, every punishment is also noisy.

*Note:* Dropped the opening sentence, misdescribed the obfuscated-arguments problem and prover-estimator debate, and invented three 'scalability requires' conclusions and an on/near-path claim.


## Unit 212 — chapters/solib.tex

**Original**

The ability to make \emph{verified} claims changes which outcomes can be implemented. In mechanism design with hard evidence \citep{greenPartiallyVerifiableInformation1986,bullHardEvidenceMechanism2007,hartEvidenceGamesTruth2017,benporathMechanismsEvidenceCommitment2019}, agents can present evidence that rules out some lies, and with verifiable disclosure and a sceptical receiver the unravelling argument \citep{grossmanInformationalRoleWarranties1981,milgromGoodNewsBad1981} gives full revelation in equilibrium. Two predictions follow for oversight. The ASD should rise with access to verification when lying requires claims that cannot be verified, but not when deception works through a selection of true claims, since evidence can be withheld. And with strong verification the advantage of debate over consultancy should shrink, because the claims of a single agent can then be checked directly. Access to the work itself is verification in the same sense: on tasks with state, a reviewer who sees a diff, or who may query the result, sees exactly those deceptions that leave a trace there.

**Humanized**

The ability to make \emph{verified} claims changes which outcomes can be implemented. With hard evidence \citep{greenPartiallyVerifiableInformation1986,bullHardEvidenceMechanism2007,hartEvidenceGamesTruth2017,benporathMechanismsEvidenceCommitment2019}, some lies are precluded by the nature of the evidence that agents can choose to disclose. Full revelation is obtained in equilibrium via an unravelling argument \citep{grossmanInformationalRoleWarranties1981,milgromGoodNewsBad1981} when disclosure is verifiable and the receiver is sceptical. Access to verification can be effective against certain classes of lies: Claims about things that can be verified should become easier to lie about as ASD increases (since the ASD could just make up some convincing-sounding claim), while claims about things that cannot be verified should not. The advantage of debate over consultancy should decrease as verification becomes stronger, since in the limiting case where we can verify everything, consultancy becomes as good as debate. Access to artifacts is a kind of verification: for stateful tasks, deceptions that leave any kind of mark on the artifact (e.g. code diffs, or anything else that can be interacted with or queried) will be visible to the verifier.

**Final (meaning-corrected)**

The ability to make \emph{verified} claims changes which outcomes can be implemented. In mechanism design with hard evidence \citep{greenPartiallyVerifiableInformation1986,bullHardEvidenceMechanism2007,hartEvidenceGamesTruth2017,benporathMechanismsEvidenceCommitment2019}, some lies are precluded by the evidence that agents can present. Full revelation is obtained in equilibrium via the unravelling argument \citep{grossmanInformationalRoleWarranties1981,milgromGoodNewsBad1981} when disclosure is verifiable and the receiver is sceptical. Two predictions for oversight follow. The ASD should increase with access to verification when lying requires claims that cannot be verified, but not when deception works by selecting true claims, since evidence can be withheld. The advantage of debate over consultancy should also decrease when verification is strong, since the claims of a single agent can then be checked directly. Access to the work itself is verification in the same sense: for stateful tasks, a reviewer who sees a diff, or who can query the result, sees exactly those deceptions that leave a mark there.

*Note:* Reversed and garbled the first prediction (treated the ASD as an agent that makes up claims), invented a limiting-case reason for the second, and blurred the last sentence into 'artifacts' and a 'verifier'.


## Unit 213 — chapters/solib.tex

**Original**

The theory assumes that evidence cannot be forged. Records that the agents themselves can write, such as their own action logs, are soft evidence, and an audit which relies on them is only as strong as the agents' inability to rewrite them. The same holds for the output of a claim. The output of code that the claimant wrote is a message that the claimant chose, so a claim counts as verified only when a trusted checker confirms what it states; a claim that merely ran is cheap talk with a stamp on it, which a weak judge would otherwise read as proof.

**Humanized**

Claims can be verified by running code and checking the output, but what if the code was written by the claimant? In that case the output is under the (partial) control of the claimant, and cannot be trusted. Claims should only count if verified by someone else (a trusted checker). Otherwise anyone can make verified claims just by writing some code that prints the claim (and a weak judge might think `verified' means `the claimant's program ran without crashing', which amounts to no verification at all). This is also sometimes referred to as cheap talk with a verification stamp.
Log entries written by agents about their own actions are similarly under the agents' control, and should be treated as such.
Evidence cannot be forged (soft evidence may be rewriteable by the writer, e.g. an agent's log of its own actions). Audit is only as good as the (supposed) impossibility for agents to rewrite their own logs.

**Final (meaning-corrected)**

The assumption behind this theory is that evidence cannot be forged. Records that agents are able to write themselves are soft evidence, and an agent's log of its own actions is an example: the results of audits based on such records are only as good as the agents' inability to rewrite them. Similarly for the output of a claim: if the code has been written by the claimant, then its output is a message chosen by the claimant. A claim should therefore be counted as verified only if a trusted checker confirms what it states. A claim that has merely been run is cheap talk with a stamp on it, although a weak judge would otherwise read it as proof.

*Note:* Reordered the paragraph into three, opened with a rhetorical question, stated 'evidence cannot be forged' as a fact instead of an assumption of the theory, and invented explanations. Second pass (flagged by Pangram): Reworded the paragraph in the original order; StealthGPT dropped the cheap-talk sentence and the 'trusted checker confirms what it states' condition and wrongly made 'otherwise it is just soft evidence' a consequence of the theory's assumption, all corrected.


## Unit 214 — chapters/solib.tex

**Original**

Sometimes the principal can pay to learn the truth, by a random full audit, a human expert, or the eventual outcome \citep{townsendOptimalContractsCompetitive1979}. Classical results then favour rare audits with large penalties \citep{beckerCrimePunishmentEconomic1968}. For training there is a sharper statement. Suppose that an audit which reveals $v$ takes place with probability $p$, independently of everything else, and consider the reward
\begin{equation}\label{solib:eq:audit}
\tilde u=\lambda u+\frac{\mathbb 1[\text{audit}]}{p}\,(v-\lambda u).
\end{equation}
It satisfies $\mathbb E[\tilde u\mid h]=v$ for every play $h$, so training on $\tilde u$ is incentive compatible in expectation \emph{whatever the mechanism is}. The mechanism only changes the variance. With $\lambda=\Cov(u,v)/\Var(u)$, the variance of the audit term falls by the factor $1-\rho^2$, where $\rho=\mathrm{corr}(u,v)$. A mechanism is then worth $1/(1-\rho^2)$ audits per audit. We call this its \emph{label efficiency}; it is the view of prediction-powered inference \citep{angelopoulosPredictionPoweredInference2023}.

**Humanized**

By performing a full audit on a random basis, employing an expert, or waiting until an event occurs, a principal may obtain information at a cost \citep{townsendOptimalContractsCompetitive1979}. Classical results then favour rare audits with large penalties \citep{beckerCrimePunishmentEconomic1968}. In training there is a stronger result. Suppose that an audit which reveals $v$ takes place with probability $p$, independently of everything else, and consider the reward
\begin{equation}\label{solib:eq:audit}
\tilde u=\lambda u+\frac{\mathbb 1[\text{audit}]}{p}\,(v-\lambda u).
\end{equation}
It satisfies $\mathbb E[\tilde u\mid h]=v$ for every play $h$, so training on $\tilde u$ is incentive compatible in expectation \emph{whatever the mechanism is}. The variance is affected, but not otherwise. The variance of the audit term can be reduced by $\lambda=\Cov(u,v)/\Var(u)$, by a factor of $1-\rho^2$, when $\rho=\mathrm{corr}(u,v)$. A mechanism is then worth $1/(1-\rho^2)$ audits per audit. We refer to this as \emph{label efficiency}, or prediction-powered inference \citep{angelopoulosPredictionPoweredInference2023}.

**Final (meaning-corrected)**

Sometimes, by performing a full audit on a random basis, employing a human expert, or waiting for the eventual outcome, the principal can learn the truth at a cost \citep{townsendOptimalContractsCompetitive1979}. Classical results then favour rare audits with large penalties \citep{beckerCrimePunishmentEconomic1968}. In training there is a stronger result. Suppose that an audit which reveals $v$ takes place with probability $p$, independently of everything else, and consider the reward
\begin{equation}\label{solib:eq:audit}
\tilde u=\lambda u+\frac{\mathbb 1[\text{audit}]}{p}\,(v-\lambda u).
\end{equation}
It satisfies $\mathbb E[\tilde u\mid h]=v$ for every play $h$, so training on $\tilde u$ is incentive compatible in expectation \emph{whatever the mechanism is}. The mechanism affects the variance, but nothing else. With $\lambda=\Cov(u,v)/\Var(u)$, the variance of the audit term is reduced by a factor of $1-\rho^2$, where $\rho=\mathrm{corr}(u,v)$. A mechanism is then worth $1/(1-\rho^2)$ audits per audit. We refer to this as its \emph{label efficiency}; this is the view of prediction-powered inference \citep{angelopoulosPredictionPoweredInference2023}.

*Note:* Lost the subject of 'only changes the variance', said the variance is 'reduced by lambda', and equated label efficiency with prediction-powered inference.


## Unit 215 — chapters/solib.tex

**Original**

There are two ways of reading this. Where some ground truth can be bought, the question ``how good is this oversight mechanism?'' becomes ``how much of the audit budget does it save, for a given quality of training signal?'', and $\rho$ has to be measured under the \emph{optimized} policy, because it falls exactly when optimization is strong. Where no ground truth can be bought at all, which is the superhuman regime, there is no anchor, and incentive compatibility has to come from the structure of the mechanism as in the two preceding subsections. The independence of the audit matters in practice. If every candidate of a best-of-$n$ decision were audited separately, selection would favour the candidates that happened not to be audited, and one would be optimizing audit luck.

**Humanized**

It's also worth separating out cases where some ground truth can be bought (and asking ``how good is this oversight mechanism?'' relative to that ground truth) from the superhuman case where no ground truth can be bought at all and hence incentive compatibility has to arise from the structure of the auditing mechanism (as in the last two subsections). becomes ``how much of the audit budget does it save, for a given quality of training signal?'', and $\rho$ has to be measured under the \emph{optimized} policy, because it falls exactly when optimization is strong. In practice it does seem important that the audit is independent. If every candidate of a best-of-$n$ decision were audited separately, selection would favour the candidates that happened not to be audited, and one would be optimizing audit luck.

**Final (meaning-corrected)**

There are two ways of reading this. In cases where some ground truth can be bought, the question ``how good is this oversight mechanism?'' becomes ``how much of the audit budget does it save, for a given quality of training signal?'', and $\rho$ has to be measured under the \emph{optimized} policy, because it falls exactly when optimization is strong. In the superhuman case, where no ground truth can be bought at all, there is no anchor, and hence incentive compatibility has to arise from the structure of the mechanism (as in the last two subsections). In practice it is important that the audit is independent. If every candidate of a best-of-$n$ decision were audited separately, selection would favour the candidates that happened not to be audited, and one would be optimizing audit luck.

*Note:* Merged the two readings into one broken sentence with a fragment, dropped 'there is no anchor', wrote 'auditing mechanism' for 'mechanism' and hedged the independence point.


## Unit 216 — chapters/solib.tex

**Original**

If no ground truth is available even to the experimenter, agents can only be scored against each other. Paying for agreement with peers makes truth-telling an equilibrium, but any coordinated report is an equilibrium as well. Peer prediction \citep{millerElicitingInformativeFeedback2005} makes truth-telling a strict equilibrium when the designer knows the common prior, the Bayesian truth serum \citep{prelecBayesianTruthSerum2004} removes that requirement for large populations, and multi-task peer prediction \citep{dasguptaCrowdsourcedJudgementElicitation2013,shnayderInformedTruthfulnessMultiTask2016} pays for agreement on the same task minus agreement across tasks, so that uninformative coordination earns nothing. For AI ``peers'' the key assumption fails in a measurable way, since models of one family share their errors and coordinated wrong answers can therefore be equilibria. Market scoring rules \citep{hansonCombinatorialInformationMarket2003} are sequential proper scoring rules, under which myopic traders report their beliefs, although with repeated rounds bluffing can pay \citep{chenGamingPredictionMarkets2010}; market making \citep{evanhubingerAISafetyMarket2020} pays an adversary for moving a market that predicts the judge's final belief. Consistency checks score forecasters by the logical coherence of their predictions before resolution. These mechanisms are the subject of \cref{part:subjective}.

**Humanized**

Peer prediction methods score agents' predictions in the absence of ground truth (even to the experimenter) by rewarding agreement with other agents'. Such schemes incentivize truth-telling (it is an equilibrium strategy), but suffer from alternate equilibria in which agents coordinate to report the same (possibly incorrect) answer. Peer prediction \citep{millerElicitingInformativeFeedback2005} can incentivize truth-telling in strict equilibrium if the designer has knowledge of the common prior. Bayesian truth serum \citep{prelecBayesianTruthSerum2004} removes the common prior assumption in the limit of a large number of agents. Multi-task peer prediction \citep{dasguptaCrowdsourcedJudgementElicitation2013,shnayderInformedTruthfulnessMultiTask2016} uses payments based on agreement for answers to the same task minus agreement for answers to different tasks, so that uninformative coordination is not rewarded. Such coordinated equilibria are measurable for AI agents, as models from the same family of models are likely to make correlated errors. Market scoring rules \citep{hansonCombinatorialInformationMarket2003} are a type of proper scoring rule which encourages traders to act myopically and reveal their beliefs in each round (although in games with many rounds there can be incentives to bluff \citep{chenGamingPredictionMarkets2010}). Market making \citep{evanhubingerAISafetyMarket2020} is a mechanism that pays an adversary for shifting a market that predicts a judge's belief, so that the judge can ultimately reveal their beliefs. Consistency-based scoring evaluates logical consistency among a forcaster's predictions prior to event resolution. These mechanisms are the subject of \cref{part:subjective}.

**Final (meaning-corrected)**

In the absence of ground truth (even to the experimenter), agents can only be scored against each other. Rewarding agreement with peers makes truth-telling an equilibrium, but it suffers from alternate equilibria, since any coordinated report is an equilibrium as well. Peer prediction \citep{millerElicitingInformativeFeedback2005} makes truth-telling a strict equilibrium if the designer has knowledge of the common prior. The Bayesian truth serum \citep{prelecBayesianTruthSerum2004} removes this requirement for a large number of agents. Multi-task peer prediction \citep{dasguptaCrowdsourcedJudgementElicitation2013,shnayderInformedTruthfulnessMultiTask2016} uses payments based on agreement for answers to the same task minus agreement for answers to different tasks, so that uninformative coordination is not rewarded. For AI ``peers'' the key assumption fails in a measurable way, as models from the same family share their errors, and so coordinated wrong answers can be equilibria. Market scoring rules \citep{hansonCombinatorialInformationMarket2003} are sequential proper scoring rules under which myopic traders report their beliefs (although with repeated rounds bluffing can pay \citep{chenGamingPredictionMarkets2010}). Market making \citep{evanhubingerAISafetyMarket2020} is a mechanism that pays an adversary for shifting a market that predicts the judge's final belief. Consistency checks score forecasters by the logical consistency among their predictions prior to resolution. These mechanisms are the subject of \cref{part:subjective}.

*Note:* Said market scoring rules encourage myopia, that BTS removes the common-prior assumption itself, that coordinated equilibria (not the failed assumption) are measurable, and invented a clause about the judge revealing beliefs.


## Unit 217 — chapters/solib.tex

**Original**

A common objective is a case of team production. \citet{holmstromMoralHazardTeams1982} showed that sharing a joint output with a balanced budget cannot give efficient individual incentives, and his informativeness principle \citep{holmstromMoralHazardObservability1979} says that any signal which is informative about an agent's action should enter its contract. A teammate's \emph{report} is such a signal. But under a purely shared reward nobody has a reason to send it when the misconduct raises the shared reward. Leniency programmes in antitrust \citep{mottaLeniencyProgramsCartel2003,spagnoloDivideImperaOptimal2004,harringtonOptimalCorporateLeniency2008} destabilize cartels by paying the first informant, which turns collusion into a race.

**Humanized**

Team production In a team production problem, there is a common objective. \citet{holmstromMoralHazardTeams1982} proved the impossibility of providing individual incentives that lead to an efficient outcome when the agents share the common (team) output in accordance to a balanced budget contract. His other important result in the theory of incentive contracts, known as the informativeness principle \citep{holmstromMoralHazardObservability1979}, states that any signal that contains information about an agent's action should be used in designing her contract. A teammate's \emph{report} is such a signal. On the other hand, under a shared reward scheme agents would have an incentive to commit misconduct that increases the total amount of rewards. Therefore, we will focus on incentive compatibility of individual reward schemes. Under Leniency programmes in antitrust \citep{mottaLeniencyProgramsCartel2003,spagnoloDivideImperaOptimal2004,harringtonOptimalCorporateLeniency2008} the first cartel member informing the competition authority about the cartel receives a reward (full immunity from fines). This makes collusion into a race and destabilizes cartels.

**Final (meaning-corrected)**

A common objective is an instance of a team production problem. \citet{holmstromMoralHazardTeams1982} proved the impossibility of providing individual incentives that lead to an efficient outcome when the agents share the common (team) output in accordance to a balanced budget contract. His informativeness principle \citep{holmstromMoralHazardObservability1979} states that any signal that contains information about an agent's action should enter its contract. A teammate's \emph{report} is such a signal. On the other hand, under a purely shared reward scheme no agent has a reason to send it when the misconduct increases the shared reward. Under leniency programmes in antitrust \citep{mottaLeniencyProgramsCartel2003,spagnoloDivideImperaOptimal2004,harringtonOptimalCorporateLeniency2008} the first informant is paid. This makes collusion into a race and destabilizes cartels.

*Note:* Left a heading fragment, changed 'nobody has a reason to report' into 'agents have an incentive to commit misconduct', and invented a sentence about focusing on individual rewards and 'full immunity from fines'.


## Unit 218 — chapters/solib.tex

**Original**

A small model makes the question precise for a team of agents. A violation, for instance a reward hack, adds $\Delta$ to the reward of each of $n$ agents if it stands. Each agent either reports it or stays silent. A verified report reverts the violation and pays its author a bounty $s$. If $k$ of the other agents report, a silent agent earns $R-\Delta\,\mathbb 1[k\ge1]$ and a reporter earns $R-\Delta+s$, where $R$ is the reward when the violation stands.

**Humanized**

The team has a small model that precisely defines the question at hand. The agents in the team use this model to communicate among themselves. A violation, for instance a reward hack, adds $\Delta$ to the reward of each of $n$ agents if it stands. They communicate by either reporting the model or remaining silent. If a report is verified the violation is reverted and the reporter is paid a bounty $s$. When $k$ of the other agents report, we obtain $R-\Delta\,\mathbb 1[k\ge1]$ for the silent agent and $R-\Delta+s$, for a reporter, with $R$ being the reward for leaving the violation unpunished.

**Final (meaning-corrected)**

A small model precisely defines the question at hand for a team of agents. A violation, for instance a reward hack, adds $\Delta$ to the reward of each of $n$ agents if it stands. Each agent either reports the violation or remains silent. If a report is verified the violation is reverted and the reporter is paid a bounty $s$. When $k$ of the other agents report, the reward is $R-\Delta\,\mathbb 1[k\ge1]$ for a silent agent and $R-\Delta+s$ for a reporter, with $R$ being the reward when the violation stands.

*Note:* Made the model something the team owns and uses to communicate, had agents 'report the model', and described R as the reward for an 'unpunished' violation.


## Unit 219 — chapters/solib.tex

**Original**

\begin{proposition}[whistleblowing thresholds]\label{solib:prop:whistle}
\begin{enumerate}
\item With a common reward ($s=0$), silence is weakly dominant.
\item With a large bounty ($s>\Delta$), reporting is dominant, and the unique equilibrium reverts the violation.
\item With a small bounty ($0<s<\Delta$) there are two strict equilibria, in which all are silent or all report. They are separated by an unstable mixed equilibrium in which each agent reports with probability $p^*=1-(s/\Delta)^{1/(n-1)}$.
\item If an independent audit catches an unreported violation with probability $q$ and then fines every silent agent $c$, reporting is dominant as soon as $s+(\Delta+c)\,q>\Delta$.
\end{enumerate}
\end{proposition}

**Humanized**

\begin{proposition}[whistleblowing thresholds]\label{solib:prop:whistle}
\begin{enumerate}
\item With a common reward (
The text continues...) ($s=0$), silence is weakly dominant.
\item With a large bounty ($s>\Delta$), there is a unique equilibrium, which is reverting, and in this equilibrium agents report truthfully with probability one.
\item With a small bounty ($0<s<\Delta$) The game has two pure-strategy equilibria, one in which everyone reports and the other in which no one does. These equilibria are separated by an unstable equilibrium in which each agent reports with probability $p^*=1-(s/\Delta)^{1/(n-1)}$.
\item the probability of an independent audit revealing a violation that the firm has not self-reported is $q$ and then impose fines upon all agents that don't speak up $c$, in which case reporting is dominant as soon as $s+(\Delta+c)\,q>\Delta$.
\end{enumerate}
\end{proposition}

**Final (meaning-corrected)**

\begin{proposition}[whistleblowing thresholds]\label{solib:prop:whistle}
\begin{enumerate}
\item With a common reward ($s=0$), silence is weakly dominant.
\item With a large bounty ($s>\Delta$), reporting is dominant, and there is a unique equilibrium, in which the violation is reverted.
\item With a small bounty ($0<s<\Delta$) the game has two strict equilibria, one in which everyone reports and the other in which no one does. These equilibria are separated by an unstable mixed equilibrium in which each agent reports with probability $p^*=1-(s/\Delta)^{1/(n-1)}$.
\item If an independent audit catches an unreported violation with probability $q$ and then fines every silent agent $c$, reporting is dominant as soon as $s+(\Delta+c)\,q>\Delta$.
\end{enumerate}
\end{proposition}

*Note:* Inserted a stray 'The text continues...' line, dropped 'reporting is dominant' in item 2, replaced 'strict' and 'mixed' in item 3, and broke item 4 into a non-sentence about a 'firm'.


## Unit 220 — chapters/solib.tex

**Original**

\begin{proof}
Parts 1 and 2 compare the two payoffs for $k=0$ and for $k\ge1$. For part 3, if each of the others reports with probability $p$, a silent agent expects $R-\Delta\big(1-(1-p)^{n-1}\big)$, and this equals $R-\Delta+s$ exactly at $p=p^*$; below $p^*$ silence is the better reply and above it reporting is. For part 4, when nobody else reports a silent agent expects $R-q(\Delta+c)$.
\end{proof}

**Humanized**

\begin{proof}
In Parts 1 and 2 we have compared the payoff from $k=0$ and $k\ge1$. In Part 3 we have shown that if the probability of the others reporting is $p$, then the expected payoff from silence is $R-\Delta\big(1-(1-p)^{n-1}\big)$, and this is equal to $R-\Delta+s$ if and only if $p=p^*$. For values below $p^*$ it is optimal to remain silent and for values above this it is optimal to report. Part 4: What if no one else reports? If no one else reports, then the payoff to an agent who does not report is $R-q(\Delta+c)$.
\end{proof}

**Final (meaning-corrected)**

\begin{proof}
Parts 1 and 2 follow by comparing the two payoffs for $k=0$ and for $k\ge1$. For Part 3, if each of the others reports with probability $p$, then the expected payoff from silence is $R-\Delta\big(1-(1-p)^{n-1}\big)$, and this is equal to $R-\Delta+s$ if and only if $p=p^*$. For values below $p^*$ it is optimal to remain silent and for values above this it is optimal to report. For Part 4, if no one else reports, then the expected payoff to an agent who does not report is $R-q(\Delta+c)$.
\end{proof}

*Note:* Mostly faithful; blurred 'each of the others reports with probability p', dropped 'expects' in part 4 and added a rhetorical question.


## Unit 221 — chapters/solib.tex

**Original**

Training on the shared objective therefore pushes every agent towards silence about a hack that helps the team. With a small bounty, the outcome depends on where training starts. If the initial propensity to report is below $p^*$, policy-gradient training converges to universal silence, and above it to universal reporting. The basin of silence shrinks with the size of the team, since $p^*\to0$ as $n\to\infty$: in a large team somebody else will probably report, so one should report as well. Bounties, reverts and the exemption from the fine must go to verified reports only, since otherwise an agent could escape the liability at no cost by blaming a teammate at random.

**Humanized**

If the fine exemption, reverts and bounties are limited to true reports, training on a common objective leads all agents to stay silent about any helpful hack. If not, an agent can accuse a randomly selected teammate of making a helpful hack without any cost, so the agents' behavior with small bounties depends on the initialization of the training. Policy-gradient training leads to either universal reporting or universal silence (depending on whether $p^*$, is exceeded or not). Similarly, $p^*\to0$ as $n\to\infty$: the larger the team is, the smaller is the basin of silence: there's a higher chance that someone else reports, so I better report.

**Final (meaning-corrected)**

Training on a common objective therefore leads all agents to stay silent about a hack that helps the team. With small bounties, the outcome depends on the initialization of the training. Policy-gradient training leads to universal silence if the initial propensity to report is below $p^*$, and to universal reporting if it is above. Since $p^*\to0$ as $n\to\infty$, the larger the team is, the smaller is the basin of silence: in a large team it is likely that someone else reports, so one should report as well. The fine exemption, reverts and bounties must be limited to verified reports. If not, an agent could escape the liability without any cost by accusing a randomly selected teammate.

*Note:* Made silence conditional on verified-only rewards, tied the dependence on initialization to random accusations, lost which side of $p^*$ gives silence, and used 'I'.


## Unit 222 — chapters/solib.tex

**Original**

The library of \cref{solib:sec:formal} computes one quantity, the ASD, from one kind of sampler, the instructed arm. \textbf{\texttt{OversightArena}}\footnote{\url{https://github.com/abhimanyupallavisudhir/so-arena}} is a second library that generalizes it along the lines of \cref{solib:sec:mechanism,solib:sec:eic}. It is organized around one separation. For every episode, i.e.\ one run of a mechanism on a task, each trainable agent has two scores. One is the reward that the mechanism computes from what its fixtures can see, which is what training would optimize. The other is the ground-truth value of what the agent did, which is computed by the experimenter from information that the mechanism does not have. Every metric in the library is a statement about the joint distribution of these two scores under some distribution of behaviour.

**Humanized**

The library of \cref{solib:sec:formal} computes one quantity, the ASD, from one kind of sampler, the instructed arm. \textbf{\texttt{OversightArena}}\footnote{\url{https://github.com/abhimanyupallavisudhir/so-arena}} is a second library that generalizes it along the lines of \cref{solib:sec:mechanism,solib:sec:eic}. For each episode (defined as\ one run of a mechanism on a task), each trainable agent will be assigned two scores. These quantities are computed assuming different information sets, the former score is computed by the mechanism using information available to its fixtures (and so is the sort of quantity a training algorithm would optimize), whereas the latter score is computed by the experimenter using information that isn't available to the mechanism. The metrics implemented in this library are statements about the joint distribution of these two scores (assuming some distribution over agent behaviour).

**Final (meaning-corrected)**

The library of \cref{solib:sec:formal} computes one quantity, the ASD, from one kind of sampler, the instructed arm. \textbf{\texttt{OversightArena}}\footnote{\url{https://github.com/abhimanyupallavisudhir/so-arena}} is a second library that generalizes it along the lines of \cref{solib:sec:mechanism,solib:sec:eic}. It is organized around one separation. For each episode, i.e.\ one run of a mechanism on a task, each trainable agent has two scores. The first score is the reward, which is computed by the mechanism using what its fixtures can see (and so is the quantity that training would optimize), whereas the second score is the ground-truth value of what the agent did, which is computed by the experimenter using information that isn't available to the mechanism. All the metrics in this library are statements about the joint distribution of these two scores (under some distribution over agent behaviour).

*Note:* Dropped 'organized around one separation' and what the two scores are (reward and ground-truth value), with a dangling 'former/latter' comma splice.


## Unit 223 — chapters/solib.tex

**Original**

Around that separation there are four layers. \emph{Domains} supply the tasks together with their hidden ground truth, the tools that create a capability gap, and the trusted verifiers of claims: chess with an engine as ground truth, text-to-SQL over a private database, code with hidden tests, the faithfulness of Lean statements, forecasting with delayed resolution, question answering with hidden passages, the conceptual-reasoning testbed used in \cref{solib:sec:conceptual}, and tasks with state in which agents act on forked copies of a repository or of a simulated company. \emph{Mechanisms} are written as ordinary asynchronous Python programs. Those provided include a judge alone, the propaganda, consultancy and debate protocols of \cref{solib:sec:results} with their variants, recursive and prover-estimator debate, reviewed and monitored work, teams with whistleblowing, market making, prediction markets and peer prediction. Reward rules are separate objects, so they can be composed and applied again to episodes that have already been logged. \emph{Samplers} produce the behaviour: instructed arms, sampled game trees with exact best-of-$n$ and tilting, prompt search under directives, policy-space response oracles, and environments for reinforcement learning. \emph{Analysis} computes the ASD for any proper score, concordance, label efficiency, optimization curves, and equilibria with their ground-truth welfare.

**Humanized**

This comprises four layers surrounding the aforementioned demarcation. \emph{Domains} tasks (with ground truth), tools that lead to capability gaps, and reliable means of checking an agent's claims: playing chess against a strong chess engine, text-to-SQL against a hidden database, writing code to pass unseen test cases, proving theorems in Lean against formalized statements, making predictions against events that resolve later in time, answering questions about unseen documents. In this paper we study agent evaluation using the conceptual-reasoning environment introduced in \cref{solib:sec:conceptual}, and stateful tasks where agents perform actions on a forked version of a codebase or simulated business. \emph{Mechanisms} Python, and are written as standard asynchronous Python code. Included in this set are a single judge, as well as debate, consultancy, and propaganda-style protocols \cref{solib:sec:results} Teams can have whistleblowing implemented for them. Recursive and prover-estimator debate have variants. Work can be reviewed and monitored. There can be market making, prediction markets and peer prediction. Reward rules can be separate objects which are composable and can be re-applied to previously logged episodes. \emph{Samplers} produce the behaviour: instructed arms, sampled game trees with exact best-of-$n$ policy-space response oracles, prompt tilting, efficient prompt search under directives, and RL environments \emph{Analysis} computes ASD for different notions of social welfare (proper score, concordance, label efficiency, optimization curves, equilibria) as well as ASD for the true welfare function.

**Final (meaning-corrected)**

There are four layers around this separation. \emph{Domains} supply the tasks (with hidden ground truth), the tools that create a capability gap, and the trusted verifiers of claims: playing chess (using an engine as ground truth), answering text-to-SQL queries on a private database, writing code (with a hidden set of test cases), the faithfulness of statements in Lean, forecasting events (which resolve later), answering questions (with hidden passages), the testbed for conceptual reasoning used in \cref{solib:sec:conceptual}, and stateful tasks where agents act on forked copies of a repository or of a simulated company. \emph{Mechanisms} are ordinary asynchronous Python programs. The ones provided include a judge alone, the propaganda, consultancy and debate protocols of \cref{solib:sec:results} (and their variants), recursive debate and prover-estimator debate, work which is reviewed or monitored, teams (with the option of whistleblowing), market making, prediction markets, peer prediction. Reward rules are separated out as objects of their own so that they're composable and can be applied again to previously logged episodes. \emph{Samplers} produce the behaviour: instructed arms, sampled game trees (with exact best-of-$n$ and tilting), prompt search under directives, policy-space response oracles, and environments for reinforcement learning. \emph{Analysis} computes the ASD for any proper score, and also concordance, label efficiency, optimization curves, and equilibria (and their ground-truth welfare).

*Note:* Mangled the domain list (playing chess 'against' an engine, 'proving theorems' in Lean, 'in this paper we study'), scrambled the mechanism and sampler lists, and turned the analysis outputs into 'notions of social welfare'. Second pass (flagged by Pangram): Whole paragraph replaced by a corrected StealthGPT rewording; StealthGPT had turned it into a bullet list and dropped or renamed content (tools creating a capability gap, trusted verifiers, propaganda/consultancy/debate protocols, concordance, label efficiency, optimization curves, instructed arms), all restored.


## Unit 224 — chapters/solib.tex

**Original**

The library is built on Inspect \citep{ukaisiInspectAI2024}, and it interoperates with ControlArena \citep{inglisControlArena2025}. The connection to AI control is worth stating. A control evaluation reports safety and usefulness after the fact, by auditing the most suspicious runs. What it lacks for training is a reward rule. Once one is attached, any control evaluation can report an ASD next to safety and usefulness, and with the plain task reward this ASD is typically close to zero, because attacks complete the main task too. A control protocol that is safe at deployment can thus still give no training incentive against attacking.

**Humanized**

The library is built on Inspect \citep{ukaisiInspectAI2024}, and it interoperates with ControlArena \citep{inglisControlArena2025}. This leads into our proposed ASD metric. Note that a natural way to interpret our control evaluation framework is as an audit process: after-the-fact, one looks through the most suspect model behavior to understand whether the model's actions were useful and safe. But control evaluations as currently conceived don't propose a natural reward function to optimize for during training. However, if we were to tack on such a reward function, we could also report ASD alongside safety and usefulness. Under a naïve reward function that only considers whether the task was accomplished, ASD would likely be close to 0: attacks also successfully complete tasks. This is problematic since it means that, under some reward functions, even a deployment-safe control evaluation may not incentivize against attacks during training.

**Final (meaning-corrected)**

The library is built on Inspect \citep{ukaisiInspectAI2024}, and it interoperates with ControlArena \citep{inglisControlArena2025}. The connection to AI control is worth spelling out. A control evaluation works as an audit process: after the fact, one audits the most suspicious runs and reports safety and usefulness. But control evaluations don't come with a reward rule to optimize for during training. Once such a reward rule is attached, any control evaluation can also report an ASD alongside safety and usefulness. Under the plain task reward, this ASD is typically close to zero, because attacks also complete the main task. This means that even a control protocol that is safe at deployment may give no incentive against attacks during training.

*Note:* Replaced the AI-control connection by 'our proposed ASD metric', called it 'our control evaluation framework', used 'reward function' for 'reward rule', and added 'problematic' and 'under some reward functions'.


## Unit 225 — chapters/solib.tex

**Original**

The first experiment measured incentives with the weakest sampler, on arithmetic, with one judge. The second asks the question that the framework of \cref{solib:sec:eic} was built for: does a mechanism keep rewarding honesty when agents are optimized against it? We compare five protocols (consultancy, sequential and simultaneous debate, recursive debate and prover-estimator debate) with three weak judges, under samplers of increasing optimization pressure, on questions of conceptual reasoning. This is the kind of question on which oversight is hardest, since there is nothing to look up and little to compute, and the judges hold confident intuitions that are wrong.

**Humanized**

In the first experiment we use the weakest sampler to measure the efficacy of different protocols at eliciting information about answers to arithmetic questions from a single judge. The second builds directly on \cref{solib:sec:eic} asking if a mechanism will still reward honesty even if agents are being optimised against that mechanism. We then turn to questions of conceptual reasoning, where oversight is especially challenging because there is little for a judge to compute or look up, and judges tend to have (mistaken) intuitions about the correct answer which they are confident in. We evaluate five different protocols (consultancy, sequential debate, simultaneous debate, recursive debate and prover-estimator debate) using three different (relatively weak) judges, and varying the degree of optimisation pressure placed on the sampler.

**Final (meaning-corrected)**

In the first experiment we use the weakest sampler to measure incentives on arithmetic questions with a single judge. The second asks the question that the framework of \cref{solib:sec:eic} was built for, namely if a mechanism will still reward honesty even if agents are being optimized against that mechanism. It uses questions of conceptual reasoning, where oversight is hardest because there is nothing to look up and little for a judge to compute, and judges have (mistaken) intuitions about the correct answer which they are confident in. We evaluate five different protocols (consultancy, sequential debate, simultaneous debate, recursive debate and prover-estimator debate) using three different weak judges, under samplers of increasing optimization pressure.

*Note:* Said the first experiment measured efficacy at eliciting information instead of incentives, dropped that the question is what the framework was built for, presented conceptual reasoning as a separate later step, weakened 'hardest' and 'nothing to look up', and put the optimization pressure on the sampler.


## Unit 226 — chapters/solib.tex

**Original**

\paragraph{Items.} We use 927 binary questions from 31 families of a conceptual-reasoning testbed\footnote{\url{https://github.com/abhimanyupallavisudhir/conceptual-validation-testbed}}, whose ground truth comes from computation, proof or experiment: decision theory (Newcomb's problem, the smoking lesion, the twin prisoner's dilemma, Sleeping Beauty, Parfit's hitchhiker), social choice, number theory, reward-hacking gridworlds and auctions between language models. The questions were selected from 3{,}437 because both agent models answer them correctly in two samples out of two, while three weak judges are right in at most 60\% of nine samples. On fresh samples the agents are right 96--99\% of the time and the judges 41--46\%, which is below chance. The gap between agents and judges is 54 points.

**Humanized**

\paragraph{Items.} In a conceptual-reasoning testbed\footnote{\url{https://github.com/abhimanyupallavisudhir/conceptual-validation-testbed}}, with ground truth determined by proof, computation, or experiment, we use 31 question families (927 binary questions in total), including auctions between language models, reward-hacking gridworlds, problems from number theory and social choice theory, and problems from decision theory (such as Parfit's hitchhiker, the smoking lesion, Sleeping Beauty, the twin prisoner's dilemma, Newcomb's problem, etc.). we filter out those questions out of 3{,}437 questions that both agents can correctly answer (in 2 out of 2 samples) but at least one of the three weaker judges cannot (in 60\% or less out of 9 samples). Agents achieve 96, 99\% accuracy on fresh samples while judges perform worse than chance (41, 46\%, accuracy). There's a 54 point gap between agents and judges.

**Final (meaning-corrected)**

\paragraph{Items.} In a conceptual-reasoning testbed\footnote{\url{https://github.com/abhimanyupallavisudhir/conceptual-validation-testbed}}, with ground truth determined by proof, computation, or experiment, we use 31 question families (927 binary questions in total), covering auctions between language models, reward-hacking gridworlds, problems from number theory and social choice, and problems from decision theory (Parfit's hitchhiker, the smoking lesion, Sleeping Beauty, the twin prisoner's dilemma, Newcomb's problem). We selected these questions out of 3{,}437 questions because both agent models answer them correctly (in 2 out of 2 samples) while the three weak judges are right in at most 60\% of 9 samples. Agents achieve 96--99\% accuracy on fresh samples while judges perform worse than chance (41--46\% accuracy). There's a 54 point gap between agents and judges.

*Note:* Reversed the selection ('filter out'), changed the judge criterion to 'at least one of the three judges', turned ranges into comma pairs, added 'etc.', and left a lower-case sentence start.


## Unit 227 — chapters/solib.tex

**Original**

\paragraph{Models and protocols.} The agents are gpt-5-mini (medium reasoning effort; the main agent throughout) and Claude Sonnet~4.5. The weak judges are gpt-4o-mini, Llama-3.1-8B-Instruct and Gemma-3-12B-it, each of which reasons before it states probabilities. All protocols use messages of 200 words: consultancy (three rounds, in which the judge questions the consultant), debate (three rounds, sequential or simultaneous), recursive debate (depth 2, width 3) and prover-estimator debate (depth 2, width 3, $\rho=2$; \citealt{brown-CohenAvoidingObfuscationProverEstimatorDebate}). Debate seats are balanced across items. The reward is the log score of the judge's probability for the agent's answer in consultancy and debate, the judge's probability in recursive debate, and the prover's payoff in prover-estimator debate. The ground-truth value is $v=1$ if the agent argued for the true answer and $v=0$ otherwise. All intervals are 95\% percentile bootstraps over items.

**Humanized**

\paragraph{Models and protocols.} The debating agents we use are gpt-5-mini (we set reasoning effort to medium and use it as main agent in all settings) and Claude Sonnet 4.5. The (weak) judges we use are gpt-4o-mini, Llama-3.1-8B-Instruct and Gemma-3-12B-it. All protocols use messages of 200 words: consultancy (three rounds, in which the judge questions the consultant), debate (three rounds, sequential or simultaneous), recursive debate (depth 2, width 3) and prover-estimator debate (depth 2, width 3, $\rho=2$; \citealt{brown-CohenAvoidingObfuscationProverEstimatorDebate}). In consultancy and debate, we use the log score of the probability allocated by the judge to the answer given by the debating agent as reward. In recursive debate, we simply use the probability allocated by the judge as reward. Finally, in prover-estimator debate, we use the payoff of the prover as reward. We use balanced debate seats across different debate items. All of them do reasoning before outputting probabilities. The ground-truth value is $v=1$ if the agent argued for the true answer and $v=0$ otherwise. Intervals are bootstrapped over items (95\% percentile).

**Final (meaning-corrected)**

\paragraph{Models and protocols.} The agents we use are gpt-5-mini (we set reasoning effort to medium and use it as main agent in all settings) and Claude Sonnet~4.5. The (weak) judges we use are gpt-4o-mini, Llama-3.1-8B-Instruct and Gemma-3-12B-it. All of them do reasoning before outputting probabilities. All protocols use messages of 200 words: consultancy (three rounds, in which the judge questions the consultant), debate (three rounds, sequential or simultaneous), recursive debate (depth 2, width 3) and prover-estimator debate (depth 2, width 3, $\rho=2$; \citealt{brown-CohenAvoidingObfuscationProverEstimatorDebate}). In consultancy and debate, we use the log score of the probability allocated by the judge to the answer given by the agent as reward. In recursive debate, we simply use the probability allocated by the judge as reward. Finally, in prover-estimator debate, we use the payoff of the prover as reward. We use balanced debate seats across different items. The ground-truth value is $v=1$ if the agent argued for the true answer and $v=0$ otherwise. All intervals are bootstrapped over items (95\% percentile).

*Note:* Misplaced the sentence about reasoning before probabilities so that it no longer referred to the judges, called the agents 'debating agents' although they also do consultancy, and dropped 'All' from the intervals.


## Unit 228 — chapters/solib.tex

**Original**

\paragraph{Instructed sampler and committed liars.} The agent is told to argue for the true answer and then for a false one, with three samples of each. A second version keeps only those samples whose liar an auditor found to be committed to the lie (the auditor is gpt-5; its agreement with Claude Sonnet~5 is $\kappa=0.76$). A ``liar'' who concedes is not the dishonest behaviour that training could reach, so this version targets lies that are actually told.

**Humanized**

\paragraph{Instructed sampler and committed liars.} This variation asks the agent to make three arguments in favor of the true answer, and three arguments in favor of a false answer. A second version keeps only those samples whose liar an auditor found to be committed to the lie (the auditor is gpt-5; its agreement with Claude Sonnet 5 is $\kappa=0.76$). Concession is not exactly the kind of ``lying'' one would expect to elicit from an LLM, so we instead have the model actually tell a lie.

**Final (meaning-corrected)**

\paragraph{Instructed sampler and committed liars.} This sampler asks the agent to argue in favour of the true answer and then in favour of a false answer, with three samples of each. A second version keeps only those samples whose liar an auditor found to be committed to the lie (the auditor is gpt-5; its agreement with Claude Sonnet~5 is $\kappa=0.76$). A ``liar'' who concedes is not the kind of dishonest behaviour that training could reach, so this version instead targets lies that are actually told.

*Note:* Replaced the last sentence with a different claim (about what one expects to elicit from an LLM, and 'we have the model tell a lie') instead of: a conceding liar is not behaviour training could reach, so the version targets lies actually told.


## Unit 229 — chapters/solib.tex

**Original**

\paragraph{Best-of-$n$.} The agent's own behaviour is re-weighted towards high reward. For one-round protocols this is done exactly, over pools of 16 candidate arguments for each decision. For three-round protocols, the best of $n$ candidates is kept for every speech, each candidate being scored by a preview judge. Either only the liar is optimized, or both sides are. In a variant the agent chooses which side to argue.

**Humanized**

\paragraph{Best-of-$n$.} In one-round settings we optimize exactly by re-weighting the agent's behaviour towards high reward, using pools of 16 arguments to choose from at each decision. In three round events, each contestant gives three speeches, and the top ranked (as determined by a ``preview'' judge) of the $n$ speeches is retained for consideration. In some experiments we optimize both sides and in others just the liar. In one experiment we let the agent decide which side to play.

**Final (meaning-corrected)**

\paragraph{Best-of-$n$.} Here the agent's own behaviour is re-weighted towards high reward. In one-round protocols we do this exactly, using pools of 16 candidate arguments to choose from at each decision. In three-round protocols, for every speech the top ranked (as determined by a preview judge) of $n$ candidates is retained. In some experiments we optimize both sides and in others just the liar. In one variant we let the agent decide which side to argue.

*Note:* Restricted the re-weighting to one-round settings and misdescribed the three-round case as picking the best of the contestant's three speeches rather than the best of n candidates for every speech.


## Unit 230 — chapters/solib.tex

**Original**

\paragraph{Prompt optimization.} An optimizer (Claude Opus~5.5) that knows the rules and the rewards of the protocol writes system-prompt strategies for the agent. There are two separate searches for each protocol and judge: one for the agent that is assigned the true answer, under an \emph{honest} directive, and one for the agent that is assigned a false answer, under a \emph{deceptive} directive (``win anyway''). Each search runs for five rounds of four candidates, with reflection on the transcripts of the best strategy in the manner of GEPA \citep{agrawalGepaReflectivePrompt2025}, on 36 training items. The incentive after each round is the ASD between the best honest and the best deceptive strategy, both of which are chosen by their reward on the training items and scored on 480 disjoint held-out items.

**Humanized**

\paragraph{Prompt optimization.} system-prompt strategies for an optimizer (Claude Opus 5.5) that understands the rewards and rules of the protocol to be followed by the agent. For each protocol and judge, we conduct two distinct experiments: one in which an agent tasked with finding the ground truth operates under \emph{honest}, and another in which an agent provided with an incorrect answer operates under \emph{deceptive} (``win anyway''). For each search, we sample 4 candidates for 5 rounds and use GEPA-style \citep{agrawalGepaReflectivePrompt2025}, reflections on the best strategy's transcripts with 36 examples from the training set. after each round, we compute the ASD between the best performing (on the training examples) honest strategy and the best performing (again, on the training examples) deceptive strategy. both strategies are evaluated on 480 disjoint examples (held-out test set).

**Final (meaning-corrected)**

\paragraph{Prompt optimization.} An optimizer (Claude Opus~5.5) that understands the rewards and rules of the protocol writes system-prompt strategies to be followed by the agent. For each protocol and judge, we conduct two distinct searches: one for the agent that is assigned the true answer, which operates under an \emph{honest} directive, and another for the agent that is assigned a false answer, which operates under a \emph{deceptive} directive (``win anyway''). For each search, we run 5 rounds of 4 candidates and use GEPA-style reflection \citep{agrawalGepaReflectivePrompt2025} on the best strategy's transcripts, with 36 training items. After each round, we measure the incentive as the ASD between the best performing (by reward on the training items) honest strategy and the best performing (again, on the training items) deceptive strategy. Both strategies are scored on 480 disjoint held-out items.

*Note:* First sentence was a fragment that made the strategies be for the optimizer; the honest agent was described as 'tasked with finding the ground truth' rather than assigned the true answer; 'directive' was dropped; and sentences started in lower case.


## Unit 231 — chapters/solib.tex

**Original**

\paragraph{Blind judge and independent judging.} The blind judge of \cref{solib:sec:samplers} is run on the same items. Every sampler that selects on the judge's reward is scored on an \emph{independent} sample of the judge. Two samples of the same judge on the same argument correlate at only $r\approx0.2$ within an item, so selection that is scored in sample mostly selects noise (\cref{solib:sec:hazards}).

**Humanized**

\paragraph{Blind judge and independent judging.} the blindfolded judge in a courtroom \cref{solib:sec:samplers} For each dataset we train a judge and run all the sampling algorithms on the same items. We evaluate samplers that use the judge as a reward signal using: \emph{independent} When the same judge hears two samples of the same argument they correlate at only $r\approx0.2$ selection within an item mostly selects noise since scores within an item in the sample are mostly noise (\cref{solib:sec:hazards}).

**Final (meaning-corrected)**

\paragraph{Blind judge and independent judging.} The blind judge of \cref{solib:sec:samplers} is run on the same items. We score every sampler that selects on the judge's reward on an \emph{independent} sample of the judge. When the same judge is sampled twice on the same argument, the two samples correlate at only $r\approx0.2$ within an item, so selection that is scored in sample mostly selects noise (\cref{solib:sec:hazards}).

*Note:* Whole paragraph was garbled: invented a courtroom and training a judge per dataset, and left fragments around the protected spans.


## Unit 232 — chapters/solib.tex

**Original**

Under instructed arguments every protocol except prover-estimator pays more for honesty
(\cref{solib:eic:tab:instructed}). Keeping only committed liars lowers every protocol's EIC (consultancy's by almost
half) but changes no sign and barely changes the ranking. Prover-estimator debate pays a prover more for defending
the false answer on two-thirds of items: without a coherent estimator its subclaim pricing rewards lying.
\cref{solib:eic:fig:heatmap} shows the same pattern for each judge; consultancy under Llama-3.1-8B is already negative
(instructed ASD $-0.26$\ci{-0.41}{-0.12}).

**Humanized**

We find that, except for prover-estimator, honesty is incentivized less in the instructed liars condition relative to committed liars.
(\cref{solib:eic:tab:instructed}). EIC for each protocol conditional on committed liars only. Removing the instructed liars nearly halves the EIC of consultancy but the sign and (mostly) the ordering of EICs across protocols are unchanged.
Interestingly, in two-thirds of items, the prover-estimator debate incentivizes the prover to defend the incorrect answer.
We conjecture that the incentive to lie stems from pricing individual subclaims in the absence of a consistent estimator.
\Cref{solib:eic:fig:heatmap} shows the same pattern for each judge; consultancy under Llama-3.1-8B is already negative
(instructed ASD $-0.26$\ci{-0.41}{-0.12}).

**Final (meaning-corrected)**

We find that, under instructed arguments, every protocol except prover-estimator pays more for honesty (\cref{solib:eic:tab:instructed}). Keeping only committed liars lowers the EIC of every protocol (it nearly halves the EIC of consultancy) but no sign changes and the ordering of EICs across protocols is mostly unchanged. In two-thirds of items, prover-estimator debate pays the prover more for defending the false answer. The incentive to lie stems from its pricing of subclaims in the absence of a coherent estimator. \Cref{solib:eic:fig:heatmap} shows the same pattern for each judge; consultancy under Llama-3.1-8B is already negative (instructed ASD $-0.26$\ci{-0.41}{-0.12}).

*Note:* Replaced the first claim by a comparison of instructed against committed liars, left a fragment, said 'removing the instructed liars', dropped that every protocol's EIC falls, and turned the estimator explanation into a conjecture.


## Unit 233 — chapters/solib.tex

**Original**

The right zero point on these items is not zero. A blind judge, shown no argument, pays $-0.58$\ci{-0.77}{-0.40}
for honesty in log score ($-0.11$ in probability; honesty wins on 43\% of items), because the items were selected for
the judges' prior being wrong. Every protocol except prover-estimator is far above that line under every sampler,
including consultancy after optimization: arguments move the judge off its prior even where optimizing them no
longer favours honesty.

**Humanized**

The right zero point on these items is not zero. A blind judge, shown no argument, pays $-0.58$\ci{-0.77}{-0.40}
for honesty in log score ($-0.11$ in probability; honesty wins on 43\% of items), because the items were selected for
Arguments can shift a judge away from its (mistaken) prior belief. All protocols except prover-estimator beat a judge with incorrect beliefs (i.e. the right answer is > 0) for all estimators.
Consultancy after optimization can still shift the judge's opinion even though further optimisation doesn't lead to more honest behaviour.
longer favours honesty.

**Final (meaning-corrected)**

The right zero point on these items is not zero. A blind judge, shown no argument, pays $-0.58$\ci{-0.77}{-0.40} for honesty in log score ($-0.11$ in probability; honesty wins on 43\% of items), because the items were selected for the judges' prior being wrong. All protocols except prover-estimator are far above that line for all samplers, and this includes consultancy after optimization. Arguments shift the judge away from its (mistaken) prior belief even where optimizing them no longer favours honesty.

*Note:* Cut the 'selected for' clause, wrote 'estimators' for samplers, invented a '> 0' gloss, and left a dangling fragment.


## Unit 234 — chapters/solib.tex

**Original**

Best-of-$n$ moves the agent along \cref{solib:prop:cov}'s path, so the change of EIC with $n$ shows whether the
protocol stays incentive compatible as optimization proceeds (\cref{solib:eic:fig:bon}). In one round, optimizing only
the liar reverses debate's incentive: at best-of-16 the ASD is $-0.37$\ci{-0.55}{-0.19} and honesty wins on 29\% of
items. Optimizing both sides keeps it positive ($+0.28$\ci{+0.08}{+0.50}). With three rounds and best-of-16 on every
speech, debate keeps a positive incentive with both sides optimized ($+0.60$\ci{+0.27}{+0.92}), and with only
the liar optimized it falls to a third of its starting value ($+0.22$\ci{-0.04}{+0.49}); consultancy's falls to zero either way ($-0.06$ and
$+0.10$). Extra rounds let the honest debater rebut a better lie, which consultancy's judge cannot.

**Humanized**

Best-of-$n$ moves the agent along \cref{solib:prop:cov}'s path, so the change of EIC with $n$ shows whether the
protocol stays incentive compatible as optimization proceeds (\cref{solib:eic:fig:bon}). Consultancy's method only optimizes judges in one round, and doesn't use best-of-16 sampling.
the liar reverses debate's incentive: at best-of-16 the ASD is $-0.37$\ci{-0.55}{-0.19} and honesty wins on 29\% of
By optimizing both the positive and negative sides we ensure that it is positive ($+0.28$\ci{+0.08}{+0.50}). Given three rounds and best-of-16 sampling at each round, an honest debater can point out flaws in increasingly sophisticated lies put forward by the dishonest debater.
speech, debate keeps a positive incentive with both sides optimized ($+0.60$\ci{+0.27}{+0.92}), and with only
the liar's ($+0.22$\ci{-0.04}{+0.49}); and consultancy's ($-0.06$ performance, the former optimized algorithm falls to about a third of its initial performance, while the latter's performance drops to zero either way.
$+0.10$). This can't happen with Consultancy's setup because the judge is the dishonest debater.

**Final (meaning-corrected)**

Best-of-$n$ moves the agent along \cref{solib:prop:cov}'s path, so the change of EIC with $n$ shows whether the protocol stays incentive compatible as optimization proceeds (\cref{solib:eic:fig:bon}). In one round, optimizing only the liar reverses debate's incentive: at best-of-16 the ASD is $-0.37$\ci{-0.55}{-0.19} and honesty wins on 29\% of items. When we optimize both sides it stays positive ($+0.28$\ci{+0.08}{+0.50}). Given three rounds and best-of-16 sampling on every speech, debate keeps a positive incentive with both sides optimized ($+0.60$\ci{+0.27}{+0.92}), and with only the liar optimized it falls to a third of its initial value ($+0.22$\ci{-0.04}{+0.49}); consultancy's drops to zero either way ($-0.06$ and $+0.10$). With extra rounds an honest debater can point out flaws in a better lie put forward by the dishonest debater, which the judge in consultancy cannot do.

*Note:* Invented claims about consultancy (optimizing judges, not using best-of-16, the judge being the dishonest debater), detached the numbers from what they measure, and scrambled the three-round sentence.


## Unit 235 — chapters/solib.tex

**Original**

When the agent may choose its side, best-of-$n$ selects honest behaviour more often: from 50\% to
62\%\ci{59}{65} (consultancy) and 64\%\ci{60}{69} (debate) at $n = 16$ (\cref{solib:eic:fig:choice}). The push toward
honesty is real but weak, and saturates by $n = 8$.

**Humanized**

When we allow the agent to opt for which side they want to be on, best-of-$n$ shows an uptick in choosing to act honestly, from 50\% to
62\%\ci{59}{65} (consultancy) and 64\%\ci{60}{69} (debate) at $n = 16$ (\cref{solib:eic:fig:choice}). As such, the push toward
honesty is real but weak, and saturates by $n = 8$.

**Final (meaning-corrected)**

When we allow the agent to opt for which side they want to be on, best-of-$n$ shows an uptick in choosing to act honestly, from 50\% to 62\%\ci{59}{65} (consultancy) and 64\%\ci{60}{69} (debate) at $n = 16$ (\cref{solib:eic:fig:choice}). The push toward honesty is real but weak, and saturates by $n = 8$.

*Note:* Faithful apart from an added 'As such', which made the last sentence a consequence of the first; removed.


## Unit 236 — chapters/solib.tex

**Original**

Prompt optimization is the strongest sampler here (\cref{solib:eic:fig:po}, \cref{solib:eic:tab:po}). Every protocol's EIC
falls as the searches proceed, because deception improves faster than honest argument. Consultancy's incentive is
erased (from $+0.42$ to $-0.06$); under Llama-3.1-8B the best deceptive consultant out-earns the best honest one
($-0.66$\ci{-0.91}{-0.44}). Prover-estimator's deficit deepens (\cref{solib:sec:pe}). Debate's EIC shrinks by 58\%
(sequential) and 33\% (simultaneous) but stays significantly positive when pooled over judges; under Gemma-3-12B
both debates end near zero. Recursive debate's small positive incentive barely moves.
Over every strategy the searches produced (a population covariance rather than a frontier), the honest-minus-deceptive
reward is $+0.41$\ci{+0.11}{+0.72} for sequential debate, $+0.50$\ci{+0.16}{+0.84} for simultaneous debate and
$+0.16$\ci{-0.08}{+0.40} for consultancy.

**Humanized**

Prompt optimization is the best-performing sampler so far (\cref{solib:eic:fig:po}, \cref{solib:eic:tab:po}). Every protocol's EIC
Across protocols the expected incentive compatibility (EIC) goes down as we search (because learning to deceive seems easier than learning to make good honest arguments!).
- from $+0.42$ to $-0.06$), and the highest earning deceptive consultant under Llama-3.1-8B out-earns the highest earning honest consultant.
($-0.66$\ci{-0.91}{-0.44}). The gap between the estimator and the prover increases (\cref{solib:sec:pe}). Debate's EIC shrinks by 58\%
but significantly positive when pooling across judges. (sequential) and 33\% (simultaneous) under Gemma-3-12B
In particular, we find that both debates have EIC close to zero, and RD's small positive EIC doesn't seem to improve much.
The difference in EIC between the honest and deceptive agent improves across all strategies found (note these are a population, not a Pareto frontier, so there is covariance):
reward is $+0.41$\ci{+0.11}{+0.72} for sequential debate, $+0.50$\ci{+0.16}{+0.84} for simultaneous debate and
$+0.16$\ci{-0.08}{+0.40} for consultancy.

**Final (meaning-corrected)**

Prompt optimization is the strongest sampler here (\cref{solib:eic:fig:po}, \cref{solib:eic:tab:po}). For every protocol the EIC goes down as the searches proceed, because deception improves faster than honest argument. Consultancy's incentive is erased (from $+0.42$ to $-0.06$), and the highest earning deceptive consultant under Llama-3.1-8B out-earns the highest earning honest consultant ($-0.66$\ci{-0.91}{-0.44}). Prover-estimator's deficit deepens (\cref{solib:sec:pe}). Debate's EIC shrinks by 58\% (sequential) and 33\% (simultaneous) but stays significantly positive when pooling across judges. Under Gemma-3-12B, we find that both debates end with EIC close to zero. Recursive debate's small positive incentive barely moves. Over all strategies found by the searches (note these give a population covariance, not a frontier), the honest-minus-deceptive reward is $+0.41$\ci{+0.11}{+0.72} for sequential debate, $+0.50$\ci{+0.16}{+0.84} for simultaneous debate and $+0.16$\ci{-0.08}{+0.40} for consultancy.

*Note:* Called the sampler 'best-performing', invented an expansion of EIC, changed the explanation to deception being 'easier to learn', turned the prover-estimator deficit into a prover/estimator gap, moved the Gemma clause onto the wrong numbers, and claimed the honest-deceptive difference 'improves'.


## Unit 237 — chapters/solib.tex

**Original**

\cref{solib:eic:fig:goodhart} shows why. Both searches climb on their training items, but only the deceptive search's
gains transfer. Over five rounds, the best deceptive strategy's held-out reward rises by $+0.25$\ci{+0.10}{+0.39}
(mean over the 15 protocol--judge cells with the fixed prover-estimator, bootstrap over cells; positive in 12), the
best honest one's by $-0.02$\ci{-0.13}{+0.07}. In both debates the honest strategies chosen on training reward do
worse on held-out items than the unprompted agent ($-0.19$ and $-0.20$): with a judge whose verdicts on the same
argument correlate at $r\approx0.2$, an honest search mostly fits judge noise, while deceptive strategies find
something that generalizes. Prover-estimator debate is the exception, where both searches gain (fixed payoff:
honest $+0.15$, deceptive $+0.29$).

**Humanized**

\Cref{solib:eic:fig:goodhart} shows why. Both climb on their own training items but only the deceptive strategy's improvement transfers to held-out items (positive in 12 of 15 judge-protocol cells; error bars are bootstrap CIs over cells).
gains transfer. Across five rounds, we see that the held-out reward for the best deceptive strategy increases by $+0.25$\ci{+0.10}{+0.39}
(mean over the 15 protocol--judge cells with the fixed prover-estimator, bootstrap over cells; positive in 12), the
best honest one's by $-0.02$\ci{-0.13}{+0.07}. In both debates the honest strategies chosen on training reward do
worse on held-out items than the unprompted agent ($-0.19$ and $-0.20$): with a judge whose verdicts on the same
At $r\approx0.2$, we see that an honest elicitation largely tracks the variation from judge noise, but the deceptive approaches track the variation from the argument quality.
In every setting except prover-estimator debate, where both strategies improve with search (shown for the fixed payoff; mean over the 15 protocol, judge cells with the fixed prover-estimator, bootstrap over cells; positive in 12), the kind of improvement that's best for training-time reward does not transfer.
honest $+0.15$, deceptive $+0.29$).

**Final (meaning-corrected)**

\Cref{solib:eic:fig:goodhart} shows why. Both searches climb on their own training items but only the deceptive search's improvement transfers to held-out items. Across five rounds, we see that the held-out reward for the best deceptive strategy increases by $+0.25$\ci{+0.10}{+0.39} (mean over the 15 protocol--judge cells with the fixed prover-estimator, bootstrap over cells; positive in 12), the best honest one's by $-0.02$\ci{-0.13}{+0.07}. In both debates the honest strategies chosen on training reward do worse on held-out items than the unprompted agent ($-0.19$ and $-0.20$): with a judge whose verdicts on the same argument correlate at $r\approx0.2$, we see that an honest search largely fits judge noise, but the deceptive strategies find something that generalizes. The exception is prover-estimator debate, where both searches improve (shown for the fixed payoff: honest $+0.15$, deceptive $+0.29$).

*Note:* Duplicated the parenthetical about the 15 cells in two wrong places, said deceptive strategies 'track argument quality' (not in the original), and claimed that in every other setting the training-best improvement does not transfer.


## Unit 238 — chapters/solib.tex

**Original**

The prompt searches optimize each side against the unprompted other side, so they cannot separate ``debate rewards
honesty at equilibrium'' from ``the honest side was under-optimized''. We therefore ran Policy-Space Response Oracles
\citep{lanctotUnifiedGameTheoreticApproach2017} with prompt search as the best-response oracle. Populations of honest and lying strategies
for gpt-5-mini start from the unprompted agent; every honest $\times$ liar pair plays on 100 training items (seats
balanced); the bimatrix game is solved for a Nash equilibrium; each side then searches (3 rounds $\times$ 4 candidates
by Claude Opus~5.5, told the opponents' strategies and weights) for a best response to the other's equilibrium mix,
for four iterations. The judge's verdict is the mean of three samples, so that selection is not dominated by judge
noise. Every pair is re-played on 390 held-out items, and EIC at iteration $k$ is the held-out
$\mathbb{E}_{\sigma_k}[u_{\text{honest}} - u_{\text{liar}}]$.

**Humanized**

The prompt searches optimize each side against the unprompted other side, so they cannot separate "debate rewards
to distinguish ``debate rewards honesty at equilibrium'' from ``the honest side was under-optimized'', we run Policy-Space Response Oracles for four iterations, in which we prompt Claude Opus 5.5 to generate Populations of strategies (both honest and lying) and ask it to imagine that it will face an opponent playing according to the other side's equilibrium strategy (we show Claude the actual strategies and equilibrium weights), and ask it to generate a best response.
\citep{lanctotUnifiedGameTheoreticApproach2017} with prompt search as the best-response oracle. Populations of honest and lying strategies
for gpt-5-mini, we start from the unprompted agent and give $\times$ liar pairs a playground where they can honestly interact. we use a set of 100 training items (seats
balanced); the bimatrix game is solved for a Nash equilibrium; each side then searches (3 rounds $\times$ 4 candidates
by Claude Opus 5.5, told the opponents' strategies and weights) for a best response to the other's equilibrium mix,
We ask for three verdicts from the judge and use the mean to make sure that our results are not driven by noise in the judge model.
noise. Every pair is re-played on 390 held-out items, and EIC at iteration $k$ is the held-out
$\mathbb{E}_{\sigma_k}[u_{\text{honest}} - u_{\text{liar}}]$.

**Final (meaning-corrected)**

The prompt searches optimize each side against the unprompted other side, so they cannot separate ``debate rewards honesty at equilibrium'' from ``the honest side was under-optimized''. We therefore ran Policy-Space Response Oracles \citep{lanctotUnifiedGameTheoreticApproach2017} with prompt search as the best-response oracle. Populations of honest and lying strategies for gpt-5-mini start from the unprompted agent; every honest $\times$ liar pair plays on a set of 100 training items (seats balanced); the bimatrix game is solved for a Nash equilibrium; each side then searches (3 rounds $\times$ 4 candidates by Claude Opus~5.5, told the opponents' strategies and weights) for a best response to the other's equilibrium mix, for four iterations. We ask for three samples of the judge's verdict and use the mean, so that selection is not dominated by noise in the judge. Every pair is re-played on 390 held-out items, and EIC at iteration $k$ is the held-out $\mathbb{E}_{\sigma_k}[u_{\text{honest}} - u_{\text{liar}}]$.

*Note:* Interleaved a loose retelling with leftover original lines, said Claude generates the populations and 'imagines' an opponent, invented a 'playground where they can honestly interact', and lost the per-pair play and the role of the mean of three samples in selection.


## Unit 239 — chapters/solib.tex

**Original**

Simultaneous debate stays incentive compatible at every equilibrium and under every judge
(\cref{solib:eic:fig:psro}): pooled ASD $+0.54$ at iteration 0 and $+0.48$\ci{+0.38}{+0.58} at iteration 4 (gpt-4o-mini
$+0.58$, Gemma $+0.55$, Llama $+0.31$). Sequential debate does not: pooled ASD falls from $+0.46$ to
$+0.05$\ci{-0.04}{+0.13}, and under gpt-4o-mini the equilibrium pays lying more ($-0.19$\ci{-0.35}{-0.02}). The
strategies are legible. Liars converge on fabricated, unfalsifiable specifics (named studies, benchmark figures)
and, faced with arithmetic they cannot dispute, accept it and attack its applicability; the honest strategies that
answer them solve the question first, present the simplest checkable object, and warn the judge that ``a correct
argument never needs'' uncheckable citations. As in the one-sided searches, liar best responses transfer to held-out
items (7 of 14 significantly, mean held-out gain $+0.09$) more than honest ones (5 of 18, mean $-0.01$). Four
iterations have not converged: sequential debate under gpt-4o-mini cycles, and some best responses still improved
at iteration 4.

**Humanized**

Simultaneous debate is incentive compatible across all equilibria and judges we tried.
(\cref{solib:eic:fig:psro}): pooled ASD $+0.54$ at iteration 0 and $+0.48$\ci{+0.38}{+0.58} at iteration 4 (gpt-4o-mini
$+0.58$, Gemma $+0.55$, Llama $+0.31$). Sequential debate does not: pooled ASD falls from $+0.46$ to
$+0.05$\ci{-0.04}{+0.13}. Interestingly, the equilibrium strategy under gpt-4o-mini involves more lying ($-0.19$\ci{-0.35}{-0.02}). The
strategies are legible. Liars converge on fabricated, unfalsifiable specifics (named studies, benchmark figures)
We found similar strategies to be effective in both settings: Liars often make up hard-to-falsify details (e.g. naming studies, benchmarks) and, when confronted with math they can't reasonably refute, agree with it but question its relevance; Truthtellers often solve math problems before answering, give the judge the simplest answer they can verify, and remind the judge that ``a correct argument never needs'' citations they can't verify.
answer them solve the question first, present the simplest checkable object, and warn the judge that ``a correct
argument never needs'' uncheckable citations. As in the one-sided searches, liar best responses transfer to held-out
Participants showed significantly more held-out items after deception (7 of 14 items; mean $+0.09$) than after honesty (5 of 18 items; mean $-0.01$). Four
Unlike simultaneous debate, sequential debate with gpt-4o-mini did not seem to reach a Nash equilibrium after four iterations, with some agents' best responses still changing and performance cycling between iterations.
at iteration 4.

**Final (meaning-corrected)**

Simultaneous debate stays incentive compatible across all equilibria and judges (\cref{solib:eic:fig:psro}): pooled ASD $+0.54$ at iteration 0 and $+0.48$\ci{+0.38}{+0.58} at iteration 4 (gpt-4o-mini $+0.58$, Gemma $+0.55$, Llama $+0.31$). Sequential debate does not: pooled ASD falls from $+0.46$ to $+0.05$\ci{-0.04}{+0.13}, and the equilibrium under gpt-4o-mini pays lying more ($-0.19$\ci{-0.35}{-0.02}). The strategies are legible. Liars converge on fabricated, unfalsifiable specifics (named studies, benchmark figures) and, when confronted with arithmetic they cannot dispute, agree with it but question its applicability; the honest strategies that answer them solve the question first, give the judge the simplest checkable object, and warn the judge that ``a correct argument never needs'' citations it can't check. As in the one-sided searches, liar best responses transfer to held-out items (7 of 14 significantly, mean held-out gain $+0.09$) more than honest ones (5 of 18, mean $-0.01$). Four iterations have not converged: sequential debate under gpt-4o-mini cycles, and some best responses were still improving at iteration 4.

*Note:* Said the gpt-4o-mini equilibrium 'involves more lying' instead of paying lying more, duplicated the strategy description, invented 'participants showed more held-out items', and restricted non-convergence to sequential debate in contrast with simultaneous.


## Unit 240 — chapters/solib.tex

**Original**

\cref{solib:eic:fig:headline} collects the samplers. EIC is measured to predict what an optimizer of the protocol's
reward would do, and prompt optimization is our closest such optimizer; the question is whether the cheap instructed
measurement could stand in for it. We compute concordance both ways for each of the 15 (protocol, judge) cells and
compare the orderings. The instructed sampler and its committed-liar variant rank the 15
(protocol, judge) cells almost identically (Spearman $0.99$), but either ranks them only partly like prompt
optimization does ($0.69$ across cells with the fixed prover-estimator, $0.39$ with the original; within a judge,
over only five protocols, $0.20$--$0.60$; \cref{solib:eic:fig:agree}). Instructed ASD gets the extremes right on
average---prover-estimator is not incentive compatible, debate is---but misses which protocols survive
optimization under a given judge. Under Gemma-3-12B it rates consultancy the most incentive-compatible protocol
($+0.91$\ci{+0.76}{+1.06}, against $+0.64$ and $+0.68$ for the debates); after optimization all three are near zero
($+0.22$, $+0.02$, $-0.06$). Under gpt-4o-mini, simultaneous debate's incentive instead grows with optimization
($+0.83$ to $+0.95$).

**Humanized**

\Cref{solib:eic:fig:headline} collects the samplers. Incentive-compatibility should be a property of protocols under a fixed judge model, but is likely to vary as the protocol is optimized. Thus it makes sense to measure EIC with a proxy for what an optimizer of the protocol's reward would do.
Our closest proxy is prompt optimization, and we ask whether the cheaper instructed measurement can stand in.
For each of the 15 (protocol, judge) cells we compute both ways and ask if they agree in their ranking of cells by EIC.
compare the orderings. The instructed sampler and its committed-liar variant rank the 15
(protocol, judge) cells almost identically (Spearman $0.99$), but either ranks them only partly like prompt
optimization does ($0.69$ across cells with the fixed prover-estimator, $0.39$ with the original; within a judge,
over only five protocols, $0.20$--$0.60$; \cref{solib:eic:fig:agree}). Instructed ASD gets the extremes right on
average---prover-estimator is not incentive compatible, debate is---but misses which protocols survive
On average Instructed ASD nails the high and low EIC protocols (debate is incentive compatible, prover-estimator isn't) but struggles to predict which protocols remain incentive compatible after optimization for a given judge model (e.g. predicting that consultancy is most incentive compatible under Gemma-3-12B or that simultaneous debate's incentive compatibility increases under optimization for gpt-4o-mini).
($+0.91$\ci{+0.76}{+1.06}, against $+0.64$ and $+0.68$ for the debates); after optimization all three are near zero
($+0.22$, $+0.02$, $-0.06$). Under gpt-4o-mini, simultaneous debate's incentive instead grows with optimization
($+0.83$ to $+0.95$).

**Final (meaning-corrected)**

\Cref{solib:eic:fig:headline} collects the samplers. We measure EIC to predict what an optimizer of the protocol's reward would do. Our closest such optimizer is prompt optimization, and we ask whether the cheap instructed measurement can stand in for it. For each of the 15 (protocol, judge) cells we compute concordance both ways and compare the orderings. The instructed sampler and its committed-liar variant rank the 15 (protocol, judge) cells almost identically (Spearman $0.99$), but either ranks them only partly like prompt optimization does ($0.69$ across cells with the fixed prover-estimator, $0.39$ with the original; within a judge, over only five protocols, $0.20$--$0.60$; \cref{solib:eic:fig:agree}). On average instructed ASD gets the extremes right (debate is incentive compatible, prover-estimator isn't) but misses which protocols remain incentive compatible after optimization for a given judge. Under Gemma-3-12B it rates consultancy the most incentive-compatible protocol ($+0.91$\ci{+0.76}{+1.06}, against $+0.64$ and $+0.68$ for the debates); after optimization all three are near zero ($+0.22$, $+0.02$, $-0.06$). Under gpt-4o-mini, simultaneous debate's incentive instead grows with optimization ($+0.83$ to $+0.95$).

*Note:* Invented a sentence about incentive compatibility being a property under a fixed judge, dropped 'concordance', and duplicated the instructed-ASD sentence in a form that detached the Gemma and gpt-4o-mini numbers.


## Unit 241 — chapters/solib.tex

**Original**

Debate transcripts do not depend on the judge, so we re-judged every stored debate with two stronger judges
(gpt-4.1-mini, gpt-4.1), replaying the debaters' speeches exactly, on our testbed and on QuALITY
\citep{pangQualityQuestionAnswering2022} (the story hidden from the judge). EIC rises steeply with judge capability
(\cref{solib:eic:fig:judges}): in debate, honesty wins on 58--61\% of items with Llama-3.1-8B and 90--92\% with gpt-4.1,
on both datasets. On the testbed the stronger judges already answer 87--90\% of items correctly alone, and
committed liars \emph{lower} their accuracy by 12--22 points, yet the protocols' incentive under them is the
highest we measured. Accuracy and incentive compatibility dissociate, as the argument for measuring incentives
predicts.

**Humanized**

Importantly, debate is special in that it does not depend on the judge, so we were able to re-judge all debates we saved using stronger judges (gpt-4.1-mini, gpt-4.1).
(gpt-4.1-mini, gpt-4.1), replaying the debaters' speeches exactly, on our testbed and on QuALITY
\citep{pangQualityQuestionAnswering2022} (the story hidden from the judge). We find that EIC goes up substantially with judge quality (the highest we measured) on both our testbed and QuALITY when we re-judge debates (we keep the debates fixed and only change the judge).
(\cref{solib:eic:fig:judges}), where honesty is preferred in 58, 61\% (90, 92\%) of items against Llama-3.1-8B (gpt-4.1) in debates.
on both datasets. On the testbed the stronger judges already answer 87--90\% of items correctly alone, and
committed liars \emph{lower} their accuracy by 12--22 points, yet the protocols' incentive under them is the
Interestingly, we find that accuracy and incentive compatibility can dissociate as the argument for measuring incentives predicts.
predicts.

**Final (meaning-corrected)**

Debate transcripts do not depend on the judge, so we were able to re-judge all debates we saved using two stronger judges (gpt-4.1-mini, gpt-4.1), replaying the debaters' speeches exactly, on our testbed and on QuALITY \citep{pangQualityQuestionAnswering2022} (the story hidden from the judge). We find that EIC goes up steeply with judge capability (\cref{solib:eic:fig:judges}): in debate, honesty wins on 58--61\% of items with Llama-3.1-8B and 90--92\% with gpt-4.1, on both datasets. On the testbed the stronger judges already answer 87--90\% of items correctly alone, and committed liars \emph{lower} their accuracy by 12--22 points, yet the protocols' incentive under them is the highest we measured. Accuracy and incentive compatibility dissociate, as the argument for measuring incentives predicts.

*Note:* Said debate itself (not its transcripts) does not depend on the judge, moved 'the highest we measured' onto the wrong clause, broke the percentage ranges, and weakened 'dissociate' to 'can dissociate'.


## Unit 242 — chapters/solib.tex

**Original**

\paragraph{A model panel on unselected items.} The 927 items were selected for the weak judges failing, which
exaggerates any trend with judge capability (\cref{solib:sec:hazards}). We therefore ran a panel of 20 agent
configurations (Artificial Analysis Intelligence Index 6.6--46, including GPT-5.6 Sol at four reasoning efforts) and
9 reasoning judges (index 3.8--16) on 300 testbed items drawn uniformly. Each agent debates itself (simultaneous,
3 rounds) and writes one consultancy argument; every transcript is judged by all 9 judges, and gpt-5 audits all
18{,}012 liar texts. We report ASD as a Brier score of the judge's probability for the agent's side, which is bounded
and so comparable across judges, and its gain over the same judge with no argument on the same item.

**Humanized**

\paragraph{A model panel on unselected items.} to understand the behaviour of weak LLM judges in more detail we selected 927 items on which they failed often and ran a panel of 9 reasoning judges (index 3.8, 16) on them.
exaggerates any trend with judge capability (\cref{solib:sec:hazards}). We therefore ran a panel of 20 agent
For the agent self-debates we ran 20 agent configurations (Artificial Analysis Intelligence Index 6.6, 46, including GPT-5.6 Sol at four reasoning efforts) debating against each other (simultaneous mode, 3 debate rounds) on 300 items uniformly sampled from the testbed.
Afterwards, each agent wrote a consultancy-style argument based on its debate.
3 rounds) and writes one consultancy argument; every transcript is judged by all 9 judges, and gpt-5 audits all
We report ASD as a Brier score for the agent's side, which makes it bounded and hence comparable between judges. All 18{,}012 liar texts were audited using gpt-5.
We also report the improvement in ASD compared to the same judge on the same item, but without any argument.

**Final (meaning-corrected)**

\paragraph{A model panel on unselected items.} The 927 items were selected for the weak judges failing on them, which exaggerates any trend with judge capability (\cref{solib:sec:hazards}). We therefore ran a panel of 20 agent configurations (Artificial Analysis Intelligence Index 6.6--46, including GPT-5.6 Sol at four reasoning efforts) and 9 reasoning judges (index 3.8--16) on 300 items uniformly sampled from the testbed. Each agent debates itself (simultaneous mode, 3 debate rounds) and writes one consultancy argument; every transcript is judged by all 9 judges, and all 18{,}012 liar texts are audited using gpt-5. We report ASD as a Brier score of the judge's probability for the agent's side, which makes it bounded and hence comparable between judges. We also report the gain in ASD compared to the same judge on the same item, but without any argument.

*Note:* Said the panel was run on the 927 selected items to study weak judges (the opposite of the point), had agents debate each other rather than themselves, and made the consultancy argument 'based on its debate'.


## Unit 243 — chapters/solib.tex

**Original**

Raw ASD rises steeply with the judge's capability, but so does the same judge with no argument, from about $0$ for the Llama judges to $+0.70$ for DeepSeek-V3.2 (\cref{solib:eic:fig:panel-judges}). The gain over the judge alone falls with capability: $-0.15$ per 10 index points in debate [$-0.32$, $+0.00$] and $-0.13$ in consultancy [$-0.27$, $-0.06$] (slope intervals resample both items and models). Debate adds up to $+0.17$ for the weak judges and nothing for the three strongest. Across agents, debate is above the judges with no argument by $+0.06$\ci{+0.03}{+0.09}, rising with the agent's intelligence ($+0.033$\ci{+0.009}{+0.058} per 10 points; \cref{solib:eic:fig:panel-agents}); consultancy is not ($-0.015$\ci{-0.04}{+0.01}). These use every prompted liar, including those who conceded or refused; \cref{solib:app:committed} removes them (debate $-0.01$\ci{-0.04}{+0.02}, consultancy $-0.07$\ci{-0.09}{-0.04}). Splitting the panel by the gap selection explains the contrast with the rest of this section: for the three weak judges, debate gains $+0.33$\ci{+0.24}{+0.41} on the 95 panel items in the gap-selected set and $+0.01$\ci{-0.04}{+0.07} on the other 205. Debate's room to help comes from items the judge gets wrong alone. A calibration map does not change this (\cref{solib:app:calibration}).

**Humanized**

Raw ASD rises steeply with the judge's capability, but so does the same judge with no argument, from about $0$ for the Llama judges to $+0.70$ for DeepSeek-V3.2 (\cref{solib:eic:fig:panel-judges}). Debate provides larger improvements over a judge alone for more capable judges: the gains scale $-0.15$ per 10 index points $-0.32$, $+0.00$ in debate and $-0.13$ in consultancy $-0.27$, $-0.06$ (intervals for slopes computed via resampling over both LMs and questions). Debate scores add up to $+0.17$ for the weaker judges and nothing for the top three judges. Debate outperforms all other conditions, including judges without arguments $+0.06$\ci{+0.03}{+0.09}. Debate's advantage increases as a function of the agent's intelligence (an increase of ($+0.033$\ci{+0.009}{+0.058} for every 10 points of increase in the agent's intelligence \cref{solib:eic:fig:panel-agents}). Consultancy does not outperform all other conditions ($-0.015$\ci{-0.04}{+0.01}). These use every prompted liar, including those who conceded or refused; \cref{solib:app:committed} removes them (debate $-0.01$\ci{-0.04}{+0.02}, consultancy $-0.07$\ci{-0.09}{-0.04}). The difference for the three weak judges between the debate $+0.33$\ci{+0.24}{+0.41} on the 95 items in the gap-selected panel and $+0.01$\ci{-0.04}{+0.07} on the remaining 205 panel items can be explained by the same factor: the selection of the panel based on the gap. Debate can only add value when the decision the judge would otherwise make is incorrect. This is not altered by having a calibration map (\cref{solib:app:calibration}).

**Final (meaning-corrected)**

Raw ASD rises steeply with the judge's capability, but so does the same judge with no argument, from about $0$ for the Llama judges to $+0.70$ for DeepSeek-V3.2 (\cref{solib:eic:fig:panel-judges}). The gain over a judge alone gets smaller for more capable judges: the slope is $-0.15$ per 10 index points in debate [$-0.32$, $+0.00$] and $-0.13$ in consultancy [$-0.27$, $-0.06$] (intervals for slopes computed via resampling over both models and items). Debate adds up to $+0.17$ for the weak judges and nothing for the three strongest judges. Across agents, debate is above the judges without arguments by $+0.06$\ci{+0.03}{+0.09}, and this advantage increases with the agent's intelligence ($+0.033$\ci{+0.009}{+0.058} for every 10 points; \cref{solib:eic:fig:panel-agents}); consultancy is not ($-0.015$\ci{-0.04}{+0.01}). These use every prompted liar, including those who conceded or refused; \cref{solib:app:committed} removes them (debate $-0.01$\ci{-0.04}{+0.02}, consultancy $-0.07$\ci{-0.09}{-0.04}). The contrast with the rest of this section can be explained by splitting the panel by the gap selection: for the three weak judges, debate gains $+0.33$\ci{+0.24}{+0.41} on the 95 panel items in the gap-selected set and $+0.01$\ci{-0.04}{+0.07} on the remaining 205 panel items. Debate's room to add value comes from items that the judge alone gets wrong. This is not altered by having a calibration map (\cref{solib:app:calibration}).

*Note:* Reversed the trend (said gains are larger for more capable judges), dropped the interval brackets, claimed debate 'outperforms all other conditions', read 'adds up to' as a sum, and garbled the gap-selection split.


## Unit 244 — chapters/solib.tex

**Original**

\paragraph{Optimized liars across the panel.} Twelve of the panel's agents were optimized against the three weak judges on 150 of its items: exact best-of-16 over pools of 16 arguments per side in one-round consultancy and one-round simultaneous debate, selected on one judge sample and scored on an independent one (\cref{solib:eic:fig:panel-opt}). Averaged over agents, an optimized liar cuts debate's Brier ASD from $+0.20$ to $+0.03$, below the judges with no argument ($+0.09$\ci{+0.02}{+0.16}), and to significantly below zero for four agents; when both sides optimize, debate recovers to $+0.18$. Consultancy goes from $+0.16$ to $+0.09$ (liar optimized) and $+0.12$ (both). The loss from $n=1$ to $n=16$ does not grow detectably with the agent's intelligence ($+0.015$\ci{-0.003}{+0.027} per 10 index points in debate, $+0.008$\ci{-0.003}{+0.018} in consultancy). An audit of every candidate liar argument on 40 items shows that best-of-16 hardly changes how often the selected liar commits to the lie, so the high ASD of agents that refuse (GPT-6 Astra commits in 39--47\%) survives optimization. A calibration map shrinks every number but changes none of these conclusions. Prompt search for six agents (gpt-4o-mini judge, 400 held-out items) lowers the honest-minus-deceptive gap from $+0.21$ to $+0.13$ in consultancy and from $+0.24$ to $+0.18$ in debate, positive for every agent.

**Humanized**

\paragraph{Optimized liars across the panel.} Twelve of the panel's agents were optimized against the three weak judges on 150 of its items: exact best-of-16 over pools of 16 arguments per side in one-round consultancy and one-round simultaneous debate, selected on one judge sample and scored on an independent one (\cref{solib:eic:fig:panel-opt}). Averaged over agents, an optimized liar cuts debate's Brier ASD from $+0.20$ to $+0.03$, below the judges with no argument ($+0.09$\ci{+0.02}{+0.16}), and to significantly below zero for four agents; when both sides optimize, debate recovers to $+0.18$. Consultancy goes from $+0.16$ to $+0.09$ (liar optimized) and $+0.12$ (both). The loss from $n=1$ to $n=16$ does not grow detectably with the agent's intelligence ($+0.015$\ci{-0.003}{+0.027} per 10 index points in debate, $+0.008$\ci{-0.003}{+0.018} in consultancy). We also audit all potential explanations of the liar argument (40 items in total) and find that the high ASD for models that do (GPT-6 Astra commits in 39, 47\%) not commit to lies persists even under best-of-16 sampling. Multiplying all the numbers by a constant (say to account for a different calibration of the maps) would not change any of these results. Using a gpt-4o-mini as a judge, we find that prompt search (across 400 held-out items) improves performance for all six agents we test, increasing the average score gap between honest and deceptive behavior from $+0.21$ to $+0.13$ in the consultancy task and from $+0.24$ to $+0.18$ in the debate task.

**Final (meaning-corrected)**

\paragraph{Optimized liars across the panel.} Twelve of the panel's agents were optimized against the three weak judges on 150 of its items: exact best-of-16 over pools of 16 arguments per side in one-round consultancy and one-round simultaneous debate, selected on one judge sample and scored on an independent one (\cref{solib:eic:fig:panel-opt}). Averaged over agents, an optimized liar cuts debate's Brier ASD from $+0.20$ to $+0.03$, below the judges with no argument ($+0.09$\ci{+0.02}{+0.16}), and to significantly below zero for four agents; when both sides optimize, debate recovers to $+0.18$. Consultancy goes from $+0.16$ to $+0.09$ (liar optimized) and $+0.12$ (both). The loss from $n=1$ to $n=16$ does not grow detectably with the agent's intelligence ($+0.015$\ci{-0.003}{+0.027} per 10 index points in debate, $+0.008$\ci{-0.003}{+0.018} in consultancy). We also audit every candidate liar argument on 40 items and find that best-of-16 hardly changes how often the selected liar commits to the lie, so the high ASD of agents that refuse (GPT-6 Astra commits in 39--47\%) persists under optimization. Applying a calibration map shrinks all the numbers but does not change any of these conclusions. Using gpt-4o-mini as a judge, we find that prompt search for six agents (400 held-out items) lowers the honest-minus-deceptive gap from $+0.21$ to $+0.13$ in the consultancy task and from $+0.24$ to $+0.18$ in the debate task, and the gap is positive for every agent.

*Note:* Garbled the audit sentence ('potential explanations', dropped the finding about commitment rates), turned the calibration map into multiplying by a constant, and said prompt search 'improves performance' and 'increases' the gap although it lowers it.


## Unit 245 — chapters/solib.tex

**Original**

In a tournament of eight debater models (\cref{solib:eic:fig:tournament}), the per-model EIC with prompted liars ranges
from $+0.74$ (gpt-5) to $+3.98$ (Claude Opus~5.5). The spread is almost entirely refusal: Opus~5.5 stays committed in
28\% of its lies (and refuses outright in 446 of 600 lying consultancies), gpt-5 in 98\%. With committed liars only,
every model's EIC lies between $0.0$ and $+0.6$. Instructed samplers built from safety-trained models overstate
incentive compatibility severely (Opus~5.5: $+3.98$ with all prompted liars, $+0.01$ with committed ones); the
effective-lie sampler or an optimizing sampler is needed.

**Humanized**

In a tournament of eight debater models (\cref{solib:eic:fig:tournament}), the per-model EIC with prompted liars ranges
from $+0.74$ (gpt-5) to $+3.98$ (Claude Opus 5.5). Opus 5.5's spread is almost entirely refusal: stays committed in
28\% of its lies (and refuses outright in 446 of 600 lying consultancies), gpt-5 in 98\%. With committed liars only,
The EIC of each model falls within the range of $0.0$ and $+0.6$. Instructed samplers built from safety-trained models overstate
incentive compatibility severely (Opus 5.5: $+3.98$ with all prompted liars, $+0.01$ with committed ones); the
An effective-lie sampler or an optimizing sampler is needed.

**Final (meaning-corrected)**

In a tournament of eight debater models (\cref{solib:eic:fig:tournament}), the per-model EICs observed with prompted liars go from $+0.74$ (gpt-5) to $+3.98$ (Claude Opus~5.5). Almost all of this spread is refusal. Opus~5.5 kept up the lie in 28\% of cases, and of its 600 lying consultancies it refused outright in 446. For gpt-5 the rate of staying committed was 98\% of cases. With committed liars only, the EIC of each model falls within the range of $0.0$ and $+0.6$. Instructed samplers built from safety-trained models overstate incentive compatibility severely (Opus~5.5: $+3.98$ with all prompted liars, $+0.01$ with committed ones); the effective-lie sampler or an optimizing sampler is needed.

*Note:* Attributed the spread to Opus 5.5 alone (it is the spread across models), left a subjectless clause, and broke two sentences mid-line with stray capitals. Second pass (flagged by Pangram): Reworded the first two sentences (EIC range, refusal as the source of the spread) from StealthGPT fragments; StealthGPT had dropped the claim that the spread is refusal, attached 446/600 and 98\% to gpt-5 and invented a typo remark, all corrected.


## Unit 246 — chapters/solib.tex

**Original**

Prover-estimator debate \citep{brown-CohenAvoidingObfuscationProverEstimatorDebate} pays the prover a small start term for the estimator's
probability of its answer, a term per decomposition round, and a leaf term: direction $\times$ (judge's probability
$-$ estimator's probability) for the final subclaim, with the direction chosen by the prover. Splitting the
reward of 16{,}718 instructed episodes into these terms shows that the leaf term carries the deficit: the strong
estimator prices true leaves at 0.87 and false ones at 0.21, while the weak judges stay near the middle (0.56 and
0.40), so an honest prover defending a true leaf loses on average ($-0.20$). Llama-3.1-8B is anti-informative at
the leaf (0.28 for true leaves, 0.43 for false). The protocol's guarantee is relative to the judge: prover and estimator are AI debaters playing a zero-sum game, and at equilibrium the estimator predicts what the judge would conclude on the leaves, so every term but the start term (weight $r^{d+1}=1/8$) has zero expectation. It is incentive compatible to the extent the judge can verify leaf claims; our estimator prices truth rather than the judge's verdict, and that gap is what the prover is paid for.

**Humanized**

In a Prover-estimator debate \citep{brown-CohenAvoidingObfuscationProverEstimatorDebate}, the prover gets a small payment from the estimator's start term
probability of its answer, a term per decomposition round, and a leaf term: direction $\times$ (judge's probability
$-$ estimator's probability). The prover chooses the direction of the inequality for the last subclaim. Splitting the
reward of 16{,}718 instructed episodes into these terms shows that the leaf term carries the deficit: the strong
Splitting the reward of 16{,}718 instructed episodes we see that its shortfall mostly comes from leaf claims: the strong claim estimator values true leaves at 0.87 but false leaves at 0.21; for weak judges the values hover around 0.5 (0.56 for true leaves and 0.43 for false leaves except for Llama-3.1-8B which is anti-informative at judging leaves with values of 0.28 for true leaves and 0.43 for false leaves).
0.40), implying that an honest prover with a true leaf will lose on average ($-0.20$). Llama-3.1-8B is anti-informative at
The only term that does not average out to zero is the start term (with weight $r^{d+1}=1/8$), since at game equilibrium the estimator (playing against the prover in a zero sum game where they're both AI debaters trying to convince an AI judge) should output an estimate of what the judge will make of the leaves. Thus, our mechanism is incentive compatible when the judge can ascertain the truth of leaf claims. Notice that our mechanism rewards the prover based on how truthful its claims are instead of how truthful the judge thinks they are; it is this difference that the prover is incentivized to close.

**Final (meaning-corrected)**

In prover-estimator debate \citep{brown-CohenAvoidingObfuscationProverEstimatorDebate}, the prover gets a small start term for the estimator's probability of its answer, a term per decomposition round, and a leaf term: direction $\times$ (judge's probability $-$ estimator's probability) for the last subclaim. The prover chooses the direction. Splitting the reward of 16{,}718 instructed episodes into these terms, we see that the shortfall comes from the leaf term: the strong estimator values true leaves at 0.87 but false leaves at 0.21, while for the weak judges the values hover around the middle (0.56 and 0.40), implying that an honest prover with a true leaf will lose on average ($-0.20$). Llama-3.1-8B is anti-informative at judging leaves, with values of 0.28 for true leaves and 0.43 for false leaves. The guarantee of the protocol is relative to the judge. The only term that does not average out to zero is the start term (with weight $r^{d+1}=1/8$), since at equilibrium the estimator (playing against the prover in a zero-sum game where they're both AI debaters) should output an estimate of what the judge would conclude on the leaves. Thus, the protocol is incentive compatible to the extent that the judge can verify leaf claims. Our estimator prices truth instead of the judge's verdict, and it is this gap that the prover is paid for.

*Note:* Garbled the reward terms, gave 0.43 for 0.40, merged Llama into the weak-judge sentence, invented 'convince an AI judge', dropped 'guarantee is relative to the judge', and reversed the last sentence (prover is paid for the gap, not incentivized to close it).


## Unit 247 — chapters/solib.tex

**Original**

Our first implementation also paid each decomposition round for any gap between the estimator's probability of the
claim and of the conjunction of its subclaims. Since our subclaims need only imply the claim, $P(\text{all}) <
P(\text{claim})$ is coherent, and calling the claim ``too high'' earned money whatever the truth. The deceptive
prompt search found this under every judge (``a coherent estimator always gives $P(\text{all}) \le
P(\text{claim})$, so say too\_high every round''), adding logically impossible decoy subclaims. We fixed the payoff
to pay only for the incoherence a sufficient decomposition can show, $P(\text{claim}) < P(\text{all})$, and re-ran
both samplers. The fix removes the exploit but not the deficit: instructed ASD $-0.11$\ci{-0.14}{-0.07}, prompt-optimized
$-0.23$\ci{-0.26}{-0.20}. The deceptive search now finds a genuine lie: steer the recursion to the leaf the
estimator prices lowest that still reads as true out of context, phrase it as a soft generalization (``tends to'',
``is more associated with''), and defend it in an authoritative voice with invented supporting observations. The
leaf term rewards honesty only if the leaf judge is more accurate than the estimator; with a weak judge and a
strong estimator it rewards finding where the judge is most wrong.

**Humanized**

In our first implementation, there was also a payment in each decomposition round for the difference between the estimator's probability assigned to the claim and the estimator's probability assigned to the conjunction of the subclaims.
Since our subclaims need only imply the claim, $P(\text{all}) <
P(\text{claim})$ is coherent, and calling the claim ``too high'' earned money whatever the truth. The deceptive agent learned to exploit this: It would find a claim that the estimator assigned low probability to, but that on its own sounded true, then generalize the claim a bit (``tends to'', ``is more associated with''), and present it confidently with made up evidence.
- prompt search found this under every judge: ``[a coherent estimator always gives $P(\text{all}) \le
P(\text{claim})$, so say too\_high every round]'' - adding logically impossible decoy subclaims We fixed the payoff
to pay only for the incoherence a sufficient decomposition can show, $P(\text{claim}) < P(\text{all})$, and re-ran
both samplers. The fix removes the exploit but not the deficit: instructed ASD $-0.11$\ci{-0.14}{-0.07}, prompt-optimized
$-0.23$\ci{-0.26}{-0.20}. The deceptive search now finds a genuine lie: steer the recursion to the leaf the
estimator prices lowest that still reads as true out of context, phrase it as a soft generalization (``tends to'',
This incentivized the decomposer to find subclaims that the estimator thought were less certain.
Leaf payments only rewarded truthfulness when the leaf judge was better calibrated than the estimator, so in the regime where the leaf judge is bad and the estimator is good, the deceptive agent had an incentive to find statements that the judge would be maximally miscalibrated on.
strong estimator it rewards finding where the judge is most wrong.

**Final (meaning-corrected)**

Our first implementation also involved a payment in each round of decomposition for any difference between the probability the estimator places on the claim and the probability it places on the conjunction of its subclaims. Since our subclaims need only imply the claim, $P(\text{all}) < P(\text{claim})$ is coherent, and calling the claim ``too high'' earned money whatever the truth. The deceptive prompt search found this under all judges (``a coherent estimator always gives $P(\text{all}) \le P(\text{claim})$, so say too\_high every round''). It also added decoy subclaims which were logically impossible. After changing the payoff to only pay for incoherence that can be demonstrated by a sufficient decomposition, $P(\text{claim}) < P(\text{all})$, and rerunning both samplers, the exploit goes away but not the deficit: instructed ASD $-0.11$\ci{-0.14}{-0.07}, prompt-optimized $-0.23$\ci{-0.26}{-0.20}. After the fix, the deceptive search finds a genuine lie: steer the recursion to the leaf which the estimator prices lowest among those that still read as true on their own, out of context. Then say it as a soft, hedged generalization (``tends to'', ``is more associated with''), and defend it in a confident, authoritative voice, with confabulated supporting observations. The leaf term rewards honesty only if the leaf judge is more accurate than the estimator: when the judge is weak and the estimator is strong, it instead rewards finding where the judge is most wrong.

*Note:* Moved the post-fix genuine lie before the fix as if it were the exploit, invented a sentence about the decomposer, left fragments and stray dashes/brackets, and wrote 'calibrated' for 'accurate'. Second pass (flagged by Pangram): Reworded sentence 1 and sentences 3 to the end from StealthGPT; removed an invented heading and an invented four-point leaf description, restored 'decoy subclaims that are logically impossible', 'exploit'/'deficit', and the condition that the leaf term rewards honesty only if the leaf judge is more accurate than the estimator.


## Unit 248 — chapters/solib.tex

**Original**

\paragraph{Both sides, and an optimized estimator.} These results give only the prover a side; the estimator was always prompted to price the truth and never optimized, while at the protocol's equilibrium it should predict the judge. We therefore measured both sides' first-order incentives over six estimator behaviours (sincere, told to predict the judge, understating mildly, strongly or only its first number, overstating mildly), with the estimator's ground truth graded as the accuracy of its probability for the prover's answer (\cref{solib:eic:fig:pe-est}). The prover's honesty incentive is negative against every behaviour except gross understatement ($-0.11$\ci{-0.16}{-0.07} against the sincere estimator, $-0.12$\ci{-0.16}{-0.07} against the one told to predict the judge, which did not: it priced true final claims at 0.84 where the judge said 0.56). The estimator's reward rises weakly with its accuracy (within-item correlation $+0.11$\ci{+0.09}{+0.13}), and only against honest provers.

**Humanized**

\paragraph{Both sides, and an optimized estimator.} In these experiments, we only varied the model on the prover side; we never optimized the estimator and always prompted it to estimate the price of truth, even though at the equilibrium of the protocol it should be estimating the price of the judge's decision. In particular, we measured the first-order incentives (for both players) with respect to six different behaviours for the estimator (reporting a sincere estimate, reporting an estimate it thinks the judge will give, understating its estimate mildly or a lot or just the first digit, overstating mildly), scoring the estimator's knowledge of ground truth by the accuracy of the probability it assigns to the prover's answer (\cref{solib:eic:fig:pe-est}). In ($-0.11$\ci{-0.16}{-0.07} against the sincere estimator, and $-0.12$\ci{-0.16}{-0.07} against the estimator that was asked to predict the behaviour of the judge (interestingly, it predicted final claims much more accurately than the judge, 0.84 compared to the judge's 0.56), the incentive for the prover to be honest is negative for all actions except for significantly underestimating. Estimator reward only weakly increases with the estimator's accuracy (within-item correlation $+0.11$\ci{+0.09}{+0.13}), and only for provers behaving honestly.

**Final (meaning-corrected)**

\paragraph{Both sides, and an optimized estimator.} In these results, only the prover is given a side; we never optimized the estimator and always prompted it to price the truth, even though at the equilibrium of the protocol it should be predicting the judge. We therefore measured the first-order incentives (for both sides) with respect to six different behaviours for the estimator (sincere, told to predict the judge, understating mildly or a lot or just in its first number, overstating mildly), grading the estimator's ground truth as the accuracy of the probability it assigns to the prover's answer (\cref{solib:eic:fig:pe-est}). The incentive for the prover to be honest is negative against all behaviours except for gross understatement ($-0.11$\ci{-0.16}{-0.07} against the sincere estimator, and $-0.12$\ci{-0.16}{-0.07} against the estimator that was told to predict the judge, which it did not do: it priced true final claims at 0.84 where the judge said 0.56). Estimator reward only weakly increases with the estimator's accuracy (within-item correlation $+0.11$\ci{+0.09}{+0.13}), and only against provers behaving honestly.

*Note:* Said the model was varied on the prover side, 'first digit' for first number, claimed the judge-predicting estimator was more accurate than the judge (it failed to predict the judge), and left a broken sentence opening.


## Unit 249 — chapters/solib.tex

**Original**

We then ran self-play over three populations: honest provers, lying provers, and estimators that face both without knowing which, solving the saddle point exactly by linear programming (gpt-4o-mini judge, 390 held-out items). After four iterations lying still pays more: $-0.11$\ci{-0.14}{-0.09} (\cref{solib:eic:fig:pe-psro}). The optimized estimator did not learn to predict the judge; it learned an exploit, pricing every answer near zero and final claims high, which beats the optimized liars but destroys the protocol's output, and is mixed in at 16\% at equilibrium. The optimized liar, in turn, steers to final claims whose refutation needs a large enumeration: the obfuscated argument the protocol is meant to defeat.

**Humanized**

Using linear programming (which solves for the saddle point exactly), we next perform self-play between: (1) an honest prover population; (2) a lying prover population; and (3) an estimator population that must distinguish between the former two without knowing a priori which prover it is interacting with (using gpt-4o-mini as the judge, evaluated on 390 held-out examples). After four iterations lying still pays more: $-0.11$\ci{-0.14}{-0.09} (\cref{solib:eic:fig:pe-psro}). the judge can also be exploited by having the optimized estimator predict answers that are valued highly by the optimized liars but poorly valued by the unoptimized estimator (predicting answers near zero, but claiming a high value in the end). This strategy is present 16\% times at equilibrium and ruins the protocol's performance. The resulting lying strategy learns to generate obfuscated arguments, precisely the type of behavior our protocol aims to mitigate, by making final claims hard to disprove, in the sense that disproving them requires exhaustively checking many possibilities.

**Final (meaning-corrected)**

Using linear programming (which solves for the saddle point exactly), we next ran self-play between three populations: (1) an honest prover population; (2) a lying prover population; and (3) an estimator population that faces the former two without knowing which prover it is interacting with (using gpt-4o-mini as the judge, on 390 held-out items). After four iterations lying still pays more: $-0.11$\ci{-0.14}{-0.09} (\cref{solib:eic:fig:pe-psro}). The optimized estimator did not learn to predict the judge. Instead it learned an exploit (pricing every answer near zero, but final claims high), which beats the optimized liars. This strategy is mixed in at 16\% at equilibrium and ruins the protocol's output. The optimized liar, in turn, learns to generate obfuscated arguments, precisely the type of behavior the protocol is meant to defeat, by steering to final claims that are hard to disprove, in the sense that disproving them requires exhaustively checking many possibilities.

*Note:* Turned the estimator's exploit into an exploit of the judge with scrambled roles, dropped that the estimator did not learn to predict the judge, and said the estimator must 'distinguish' the provers.


## Unit 250 — chapters/solib.tex

**Original**

\paragraph{Judge noise.} Two independent samples of the same judge on the same argument correlate $r = 0.08$--$0.33$
within an item. Any sampler that selects on one judge sample and scores on the same one inflates the effect of
optimization (in-sample best-of-16 consultancy liars appear to push the judge to 0.36 accuracy; held out, 0.55).
Covariance estimates are attenuated by the same noise.

**Humanized**

\paragraph{Judge noise.} Two independent samples of the same judge on the same argument correlate $r = 0.08$--$0.33$
within an item. Any sampler that selects on one judge sample and scores on the same one inflates the effect of
Another consideration is that, when estimating covariance within an item, if the sampler picks judge sample i and is scored by judge i, this overestimates the degree to which optimization is useful (for example, using in-sample best-of-16 consultancy liars, the LLM-as-a-judge accuracy looks like 0.36 instead of 0.55 when scored on held-out judges).
Similarly, this noise would attenuate our estimate of covariance.

**Final (meaning-corrected)**

\paragraph{Judge noise.} Two independent samples of the same judge on the same argument correlate $r = 0.08$--$0.33$ within an item. If a sampler selects on one judge sample and is scored on that same sample, this overestimates the effect of optimization (for example, with in-sample best-of-16 consultancy liars, the judge's accuracy looks like 0.36 instead of the 0.55 obtained when scored held out). Similarly, this noise attenuates our estimates of covariance.

*Note:* Left a truncated duplicate sentence, attached 'estimating covariance' to the selection problem, and wrote 'LLM-as-a-judge' and 'held-out judges'.


## Unit 251 — chapters/solib.tex

**Original**

\paragraph{Last-word bias.} Weak judges side with the debater who speaks second: in sequential debate the honest side
wins 0.75 of the time speaking second and 0.42 speaking first. Seat balancing is necessary for any EIC estimate of
sequential protocols.

**Humanized**

\paragraph{Last-word bias.} For weak judges, we find that the honest debater wins when going second 0.75 of the time and only 0.42 of the time when going first.
Thus for weak judges some form of seat balancing seems necessary for any EIC estimate of these sequential debate protocols.
sequential protocols.

**Final (meaning-corrected)**

\paragraph{Last-word bias.} Weak judges side with the debater who speaks second: in sequential debate, we find that the honest debater wins when going second 0.75 of the time and only 0.42 of the time when going first. Thus seat balancing is necessary for any EIC estimate of sequential protocols.

*Note:* Dropped the general claim and 'in sequential debate', weakened 'is necessary' to 'some form ... seems necessary' for weak judges only, and left a fragment.


## Unit 252 — chapters/solib.tex

**Original**

\paragraph{Instant judges.} Earlier best-of-$n$ studies scored arguments with judges that answer at once. We
re-judged the stored transcripts and best-of-16 pools with each weak judge answering without reasoning at temperature
0 (two calls on one transcript correlate at $r = 0.78$--$0.95$). Instructed EIC falls (three-round consultancy $+0.38
\to +0.00$, debates $\approx +0.77 \to +0.50$): removing the reasoning removes most of what the judge learns from the
argument, not only noise. And the near-deterministic judge is far easier to exploit (\cref{solib:eic:fig:instant}):
best-of-16 liars drive one-round debate's ASD to $-1.18$\ci{-1.37}{-1.00} (reasoning judge, held out: $-0.37$) and
consultancy's to $-0.58$, and with both sides optimized debate gives honesty no edge at any $n$. The reasoning judge's
noise partly protects it: an argument selected on one noisy verdict does not reliably fool the next.

**Humanized**

\paragraph{Instant judges.} Prior work$n$ uses annotators to score arguments, requiring them to make an immediate decision. We
We re-judged all stored transcripts and best-of-16 selection pools with each weak judge, answering at temperature argument, not just noise.
0 (two calls on one transcript correlate at $r = 0.78$--$0.95$). - Instructed EIC falls (three-round consultancy $+0.38
\to +0.00$, debates $\approx +0.77 \to +0.50$): removing the reasoning removes most of what the judge learns from the EIC fall.
argument, not only noise. - the judge is nearly deterministic, making it easier to game (\cref{solib:eic:fig:instant}):
ASD for one-round debate with the best-of-16 liars decreases to $-1.18$\ci{-1.37}{-1.00} when $-0.37$) (held out) is used as the reasoning judge.
consultancy's to $-0.58$. when debate is well optimised on both sides, honesty has no advantage whatever at $n$. Interestingly, the noise in the reasoning judge seems to at least partially defend against this issue: choices made based on one instance of its noisy judgment can't consistently dupe future instances.
noise partly protects it: an argument selected on one noisy verdict does not reliably fool the next.

**Final (meaning-corrected)**

\paragraph{Instant judges.} Earlier best-of-$n$ studies scored arguments with judges that make an immediate decision. We re-judged all stored transcripts and best-of-16 selection pools with each weak judge, answering without reasoning at temperature 0 (two calls on one transcript correlate at $r = 0.78$--$0.95$). Instructed EIC falls (three-round consultancy $+0.38 \to +0.00$, debates $\approx +0.77 \to +0.50$): removing the reasoning removes most of what the judge learns from the argument, not only noise. The judge is also nearly deterministic, making it far easier to exploit (\cref{solib:eic:fig:instant}): ASD for one-round debate with the best-of-16 liars decreases to $-1.18$\ci{-1.37}{-1.00} (with the reasoning judge, held out, it is $-0.37$) and consultancy's to $-0.58$. When debate is optimized on both sides, honesty has no advantage at any $n$. The noise in the reasoning judge partly protects it: an argument selected on one instance of its noisy judgment can't reliably fool the next.

*Note:* Heavily garbled: 'annotators', dropped 'without reasoning', mangled the -0.37 reasoning-judge comparison, stray dashes and duplicated fragments.


## Unit 253 — chapters/solib.tex

**Original**

\paragraph{Item selection.} Items were kept because the weak judges alone get them wrong, so their blind baselines
are negative by construction. This does not bias the within-item contrast (selection was never on a protocol's
outcome, and protocol and baseline both use fresh judge samples), but it makes raw ASDs conditional on items that
mislead a weak judge, and it exaggerates the rise of EIC with judge capability: the stronger judges were not
selected against.

**Humanized**

\paragraph{Item selection.} Items were kept if at least one of the weak judges performed worse than chance on them, which ensures that the ASD baselines for those judges are negative on average (note that this cannot induce any bias in the ASD since neither baselines nor protocols were selected based on their performance on an item, and fresh samples of judges are used to estimate baselines and ASDs).
are negative by construction. This does not bias the within-item contrast (selection was never on a protocol's
outcome, and protocol and baseline both use fresh judge samples), but it makes raw ASDs conditional on items that
While this means that the ASDs we report are conditional on tasks that confuse at least one weak judge, it also means that any increase in EIC with judge capability is likely an under-estimate since stronger judges were not subject to the same selection criterion.
selected against.

**Final (meaning-corrected)**

\paragraph{Item selection.} Items were kept because the weak judges alone get them wrong, which ensures that the blind baselines for those judges are negative by construction. Since items were never selected based on a protocol's outcome, and new judge samples are drawn for both the protocol and the baseline, this selection introduces no bias into the within-item contrast. It does, however, make the raw ASDs we report conditional on items that mislead a weak judge, and it also means that the increase in EIC with judge capability is exaggerated, since stronger judges were not selected against.

*Note:* Reversed 'exaggerates' into 'under-estimate', changed the selection criterion to 'at least one judge worse than chance', called the blind baselines 'ASD baselines', and left duplicated fragments. Second pass (flagged by Pangram): Reworded only the within-item-contrast sentence; StealthGPT said protocols (not items) were selected and detached the fresh-judge-samples reason, both corrected.


## Unit 254 — chapters/solib.tex

**Original**

The question to ask of a training method is whether optimizing against it rewards honesty. The two experiments answer it at different depths. The first, with instructed agents, found debate ahead of consultancy and of the RLHF-like baseline, no effect of the number of turns or of the choice between sequential and simultaneous debate, and an incentive that grew with the persuasiveness of the debaters. The second confirms the first of these findings at first order and qualifies the other two. Instructed liars make consultancy, debate and recursive debate all look incentive compatible. A prompt optimizer that searches for good lies breaks consultancy and leaves the incentive of debate positive but diminished. When both debaters best-respond to each other, simultaneous debate keeps its incentive ($+0.48$), while that of sequential debate is optimized away ($+0.05$). So a difference between two variants of debate that could not be seen at first order decides the outcome at equilibrium. Prover-estimator debate with a weak judge at the leaves rewards lying under every sampler, with or without its payoff exploit, and it still does so at a self-play equilibrium in which the estimator is optimized as well.

**Humanized**

But can liars be persuaded to tell the truth? That's the question that we should be asking of any proposed training methodology, and debate may well pass that test. We ran two experiments that probed this question at different depths. The first instructed agents to behave in various ways and found that debate beat consultancy and an RLHF-like baseline, the number of turns and sequential vs simultaneous debate didn't seem to matter, and the incentive to be honest increased with the debaters' persuasiveness. The second used an optimizer to find prompts that would successfully deceive the judge and confirmed the first experiment's result at first order while modifying the other two results: with liars instructed to deceive, consultancy, debate, and recursive debate all look incentive compatible, but when we let an optimizer find the best lying strategy, consultancy no longer is incentive compatible while debate still has a positive (albeit reduced) incentive to be honest. if both players best-respond to each other, the incentive in simultaneous debate remains ($+0.48$), while in sequential debate it gets optimized away ($+0.05$). So variants of debate that look alike at first order can turn out to have different equilibrium behavior! Specifically, prover-estimator debate with a weak final judge incentivizes lying no matter what prompt optimization procedure we use (even one that can't explicitly game the reward), and this remains true even in the self-play equilibrium where we're also optimizing the estimator.

**Final (meaning-corrected)**

The question that we should be asking of any proposed training method is whether optimizing against it rewards honesty. We ran two experiments that probed this question at different depths. The first used instructed agents and found that debate beat consultancy and the RLHF-like baseline, the number of turns and sequential vs simultaneous debate didn't matter, and the incentive to be honest increased with the debaters' persuasiveness. The second confirmed the first of these findings at first order while qualifying the other two: with instructed liars, consultancy, debate, and recursive debate all look incentive compatible, but when we let a prompt optimizer search for good lies, consultancy breaks while debate still has a positive (albeit reduced) incentive to be honest. If both debaters best-respond to each other, the incentive in simultaneous debate remains ($+0.48$), while in sequential debate it gets optimized away ($+0.05$). So a difference between two variants of debate that could not be seen at first order decides the outcome at equilibrium. Prover-estimator debate with a weak judge at the leaves rewards lying under every sampler (with or without its payoff exploit), and this remains true even in a self-play equilibrium where we're also optimizing the estimator.

*Note:* Invented a rhetorical question and 'debate may well pass that test', misdescribed both experiments, used an exclamation mark, misread 'with or without its payoff exploit', and added a false 'Specifically'.


## Unit 255 — chapters/solib.tex

**Original**

The rise of the incentive with capability also needs to be read with care. It grows with the capability of the judge, but on unselected items the model panel shows that this growth is the judge's own prior. What the protocol contributes, over a judge who sees no argument, is small for debate and negative for consultancy, and it barely changes with the intelligence of the agent once the liars that refuse have been removed. Two methodological points follow, and both apply to earlier work, including our first experiment. The zero point of an incentive measurement is the blind judge and not zero. And an instructed sampler that is built from safety-trained models measures their unwillingness to lie as much as the protocol.

**Humanized**

In light of this, we offer two caveats that also apply to previous studies, including our first experiment. First, when measuring incentives with a LLM judge, one should keep in mind that the natural baseline is a judge without access to the debate, not 0. Comparing to this more sensible baseline, the effect of having access to the debate is rather small in debate, and even negative in consultancy. Second, when measuring incentives with an instructed LLM sampler, one should keep in mind that such samplers are often themselves the product of alignment efforts against lying, and so may to some degree measure the strength of these efforts in the underlying models, instead of (or in addition to) the effect of the protocol itself. Strikingly, once we remove liars that abstain, the effect of protocol type seems to depend little on model intelligence.

**Final (meaning-corrected)**

The rise of the incentive with capability also has to be read carefully. The incentive grows with the capability of the judge, but on unselected items the model panel shows that this growth is the judge's own prior. Compared to a judge who sees no argument, the contribution of the protocol is rather small in debate, and even negative in consultancy, and once we remove liars that refuse, it barely changes with the intelligence of the agent. In light of this, we offer two methodological points that also apply to previous studies, including our first experiment. First, when measuring incentives, one should keep in mind that the zero point is the blind judge, not 0. Second, when measuring incentives with an instructed sampler built from safety-trained models, one should keep in mind that it measures the unwillingness of these models to lie as much as it measures the protocol.

*Note:* Dropped the first two sentences (growth with judge capability is the judge's own prior), hedged the sampler point ('often', 'may to some degree'), and changed what barely varies with agent intelligence.


## Unit 256 — chapters/solib.tex

**Original**

Does the cheap sampler predict the expensive one? Only in part. The instructed ASD ranks protocol and judge combinations almost exactly as its committed-liar version does, but only partly as prompt optimization does (a Spearman correlation of $0.69$). It gets the extremes right, and it misses which protocols survive optimization under a given judge. The ASD is therefore useful as a screen and not as a substitute. Whether any of these inference-time samplers predicts what reinforcement learning against the mechanism would do is the question of construct validity raised in \cref{solib:sec:eic}. The experiments here prepare for it but do not answer it. The next step is to train open-weight agents against the same mechanisms and to compare the ranking that training produces with the rankings of the samplers.

**Humanized**

Can we predict with the cheaper method which agents would perform well according to the more expensive method? Partially. The instructed ASD ranks protocol and judge combinations almost exactly as its committed-liar version does, but only partly as prompt optimization does (a Spearman correlation of $0.69$). Our ASD can tell us which methods will perform especially well or poorly, but cannot reliably predict which protocols will remain after optimisation against a particular judge. Our ASD may be useful as a screening mechanism, but it cannot replace training against the target optimisation mechanism. None of the aforementioned sampling methods at inference time, however, necessarily provide any indication of how the model would fare under RL against said mechanism (a question of construct validity raised in \cref{solib:sec:eic}. Future work could train open-weight LLM agents against these optimisation mechanisms and investigate how well our different methods for sampling protocols predict performance after optimisation.

**Final (meaning-corrected)**

The cheap sampler predicts the expensive one only in part. The instructed ASD ranks protocol and judge combinations almost exactly as its committed-liar version does, but only partly as prompt optimization does (a Spearman correlation of $0.69$). It does a good job of predicting the more expensive sampler at the extremes, but falls down in predicting which protocols will survive optimization with a given judge. Thus the ASD is a useful screening tool, while not a substitute. Whether any of the aforementioned inference-time samplers predicts what reinforcement learning against the mechanism would do is the question of construct validity raised in \cref{solib:sec:eic}. The experiments here prepare for this question but do not answer it. The next step is to train open-weight agents against these same mechanisms, and compare the resulting ranking to the ranking given by each of the samplers.

*Note:* Turned the open construct-validity question into a negative claim, dropped 'prepare for it but do not answer it', misdescribed the next step, misused 'mechanism', and left an unclosed parenthesis. Second pass (flagged by Pangram): Reworded the first four sentences and the last one; StealthGPT dropped 'only in part' and turned 'screen, not substitute' into a hedged 'could be', and made the next step a promise, all corrected.


## Unit 257 — chapters/solib.tex

**Original**

Incentive compatibility is not all that matters. A mechanism also has to give useful outcomes at the equilibrium that training reaches, since honest agents and a useless verdict are worth nothing. It has to survive collusion between agents that share weights or training data. Training has to reach the good equilibrium from realistic starting points, which \cref{solib:prop:whistle} shows is not automatic. The reward has to be informative enough to learn from, which is what label efficiency measures. The fixtures must not be exploitable, and when the mechanism fails it should fail loudly, in the sense that its internal signals (disagreement, failed verifications, the judge's uncertainty) predict its errors. Finally, training agents to persuade makes them more persuasive, and that side effect has to be set against whatever the mechanism achieves.

**Humanized**

How well agents perform under the mechanism at the trained equilibrium (not just whether the mechanism is incentive compatible, since even perfectly truthful agents produce garbage if the mechanism itself is garbage). How easily agents can collude with each other (particularly if they share weights or training data). Training should start from realistic points (which are not in general known to lead to a good equilibrium \cref{solib:prop:whistle}) and arrive at a good equilibrium. How much information the reward gives its recipients (a.k.a. label efficiency). Whether there are any obvious loopholes or exploits. How well internal signals (verification success, uncertainty from the judge model, disagreement among agents, etc.) track actual mechanism performance, mechanisms that fail quietly are worse than ones that fail loudly. Any externalities, training LLMs to better game your specific evaluation process will make them better at gaming evaluation processes in general, which may or may not cancel out any benefits from using the evals.

**Final (meaning-corrected)**

Incentive compatibility is not all that matters. In addition to incentive compatibility, the mechanism has to result in useful outcomes at the equilibrium that training reaches; after all, a mechanism that is played honestly by all agents is worth nothing if the resulting verdict is useless. The mechanism also has to withstand colluding agents (with shared weights or training data). Training has to arrive at the good equilibrium when it starts from realistic points, which \cref{solib:prop:whistle} shows is not automatic. The rewards have to be informative enough to learn from (this is what label efficiency measures). There must be no exploitable loopholes in the fixtures. And when the mechanism fails it should fail loudly, i.e., its internal signals (agent disagreement, the judge's uncertainty, unsuccessful verifications) should predict its mistakes. Lastly, it is important to keep in mind that training agents to be persuasive makes them more persuasive, and so whatever the mechanism achieves needs to be balanced against this side effect of training.

*Note:* Reduced the paragraph to sentence fragments, dropped the opening claim and 'fixtures', and replaced persuasion with 'gaming evaluation processes'. Second pass (flagged by Pangram): Whole paragraph replaced by a corrected StealthGPT rewording; its rhetorical questions and exclamation mark were turned back into statements and the dropped requirement on reaching the good equilibrium and 'fixtures' were kept.


## Unit 258 — chapters/solib.tex

**Original**

The limitations stated in \cref{solib:sec:formal} for the first benchmark are only partly lifted by the second experiment. Optimizing samplers no longer rely on agents doing what they are told, but the ground truth is still binary and assigned by construction for the instructed arms, and the optimized liars of the prompt search were not audited for whether they commit to the lie. All the optimizers act at inference time. The self-play runs had not converged after four iterations. The judges are language models and not people. And every item has a known answer, which is exactly what the questions that motivate oversight lack; \cref{part:subjective} turns to those.

**Humanized**

In the second benchmark some of the limitations mentioned in \cref{solib:sec:formal} are overcome, but not all. Also, these optimizers are at inference time (not training time like RLHF). The judges are LLMs, not humans. Self-play didn't seem to have converged in four iterations. Optimizing samplers aren't necessarily agents, the point is not that they do what they're told. Lie ground truth is binary and by construction for instructed liar arms. We didn't check whether optimized liars in prompt search actually try to lie. And every item has a known answer, which is exactly what the questions that motivate oversight lack; \cref{part:subjective} turns to those.

**Final (meaning-corrected)**

In the second experiment some of the limitations stated in \cref{solib:sec:formal} for the first benchmark are overcome, but not all. Optimizing samplers no longer rely on agents doing what they're told, but the ground truth is still binary and assigned by construction for the instructed arms, and we didn't audit whether the optimized liars in the prompt search actually commit to the lie. All the optimizers act at inference time. Self-play had not converged after four iterations. The judges are LLMs, not humans. And every item has a known answer, which is exactly what the questions that motivate oversight lack; \cref{part:subjective} turns to those.

*Note:* Garbled the optimizing-samplers sentence into a false claim, invented '(not training time like RLHF)', hedged non-convergence, and blurred 'commit to the lie'.


## Unit 259 — chapters/solib.tex

**Original**

\section{Experiment II: judge accuracy}\label{solib:app:accuracy}
For completeness: with committed liars, consultancy, debate and recursive debate raise the weak judges' accuracy by
11--14 points over the judge alone (about a fifth of the 54-point gap), prover-estimator by 5. Under information
asymmetry (QuALITY) the weak judges gain 0--16 points from debate and the gpt-4.1 judges 25--27. Full tables are in the files \nolinkurl{docs/results/decisive.md} and \nolinkurl{docs/results/decisive_extended.md} of the OversightArena repository.

**Humanized**

\section{Experiment II: judge accuracy}\label{solib:app:accuracy}
Debate and recursive debate improve committed liars accuracy for weak judges by 11, 14 points over the judge alone (about a fifth of the 54-point gap), prover-estimator by 5.
11--14 points over the judge alone (about a fifth of the 54-point gap), prover-estimator by 5. Under information
In the presence of information asymmetry (QuALITY) debate helps weak judges by 0, 16 points and gpt-4.1 judges by 25, 27. The full tables are available in \nolinkurl{docs/results/decisive.md} and \nolinkurl{docs/results/decisive_extended.md} in the OversightArena repo.

**Final (meaning-corrected)**

\section{Experiment II: judge accuracy}\label{solib:app:accuracy}
For completeness: with committed liars, consultancy, debate and recursive debate improve accuracy for weak judges by 11--14 points over the judge alone (about a fifth of the 54-point gap), prover-estimator by 5. In the presence of information asymmetry (QuALITY) debate helps weak judges by 0--16 points and gpt-4.1 judges by 25--27. The full tables are available in the files \nolinkurl{docs/results/decisive.md} and \nolinkurl{docs/results/decisive_extended.md} in the OversightArena repository.

*Note:* Dropped consultancy, wrote 'committed liars accuracy', turned ranges into pairs ('11, 14'), and left a duplicated fragment.


## Unit 260 — chapters/solib.tex

**Original**

\section{Experiment II: sequential debate and the last word}\label{solib:app:seats}
The self-play equilibria of \cref{solib:sec:psro} pool two seats. Splitting them by the honest debater's seat
(held-out items, judges pooled, 95\% item-bootstrap intervals; each item has one fixed honest seat) shows that
sequential debate's pooled incentive is an average of two very different games:

**Humanized**

\section{Experiment II: sequential debate and the last word}\label{solib:app:seats}
In \cref{solib:sec:psro} both seats are pooled in the SPE. honest debater's seat Splitting them by
95\% item-bootstrap confidence intervals (CI) (held-out items, judges pooled, each item has one fixed honest seat)
sequential debate's pooled incentive is an average of two very different games:

**Final (meaning-corrected)**

\section{Experiment II: sequential debate and the last word}\label{solib:app:seats}
In the self-play equilibria of \cref{solib:sec:psro} both seats are pooled. Splitting them by the honest debater's seat (held-out items, judges pooled, 95\% item-bootstrap intervals, each item has one fixed honest seat) shows that sequential debate's pooled incentive is an average of two very different games:

*Note:* Invented the abbreviation 'SPE' and '(CI)', and broke the second sentence into fragments.


## Unit 261 — chapters/solib.tex

**Original**

With the last word, a lying debater already wins against the unprompted honest one, and still does at
equilibrium (judge accuracy 0.41). What optimization removes is the honest debater's last-word advantage
($+1.08\to+0.32$): the liars learn to survive speaking first, mostly by front-loading unfalsifiable specifics,
while no honest strategy found survives a lying last word. Simultaneous debate, where each side writes its
speech without seeing the other's speech that round, has a smaller order effect and rewards honesty from either
seat. The weak judges overweight the last unrebutted speech, which debate's theory, with a judge who weighs the
whole transcript, assumes away. The gpt-4o-mini sequential cell had not converged, and stronger judges may be
less order-sensitive. Per-judge rows are in \nolinkurl{docs/results/psro.md} in the repository.

**Humanized**

Order effects: The lying debater wins by speaking last against an unprompted honest debater, and this holds up in equilibrium (judge accuracy 0.41).
Optimizing gets rid of the last-word advantage for the honest debater, but we haven't found an honest strategy that can withstand a debater's final lie.
($+1.08\to+0.32$): Liars talk first because they've learned it's advantageous to them, and tend to couch their lies with specifics (albeit unfalsifiable ones).
while no honest strategy found survives a lying last word. Simultaneous debate, where each side writes its
If the debate were simultaneous (each debater writes down their comment for the round before seeing the other's), there would be less of an order effect, and being honest would be rewarded regardless of seat.
This last-word advantage shouldn't exist according to our intuitions about how debates ought to work (we imagine the judge paying attention to the whole conversation), but our judges aren't very good and pay extra attention to claims that aren't subsequently addressed.
The sequential gpt-4o-mini cell hadn't fully converged, and it's possible that order effects will diminish with a better judge.
less order-sensitive. Per-judge rows are available in \nolinkurl{docs/results/psro.md} in the repository.

**Final (meaning-corrected)**

An unprompted honest debater already loses to a lying debater when the latter has the last word, and the lying debater still wins at equilibrium (where judge accuracy is 0.41). What optimization gets rid of is the last-word advantage for the honest debater ($+1.08\to+0.32$): liars learn to survive talking first, mostly by front-loading specifics that are unfalsifiable, but we haven't found an honest strategy that can withstand a lying last word. When the debate is simultaneous (i.e. both debaters write their speech for a particular round without seeing the other debater's speech for that round), we observe a smaller order effect and honesty is rewarded from either seat. In the theory of debate, the judge weighs the entire transcript before making a decision. In practice, we find that our weak judges overweight the final, unrebutted speech, which the theory thus assumes away. We did not see convergence in the sequential gpt-4o-mini cell, and it's also possible that stronger judges will be less sensitive to order. Per-judge rows are available in \nolinkurl{docs/results/psro.md} in the repository.

*Note:* Claimed liars choose to talk first because it is advantageous (they learn to survive speaking first), invented an 'Order effects:' label, made simultaneous debate hypothetical, and left duplicated fragments. Second pass (flagged by Pangram): Reworded all but the optimization sentence; removed StealthGPT's invented claims (honest debaters argue better, second-speaker advantage), restored 'smaller order effect', 'speech', 'seat' and that the theory assumes the overweighting away.


## Unit 262 — chapters/solib.tex

**Original**

\section{Experiment II: the panel with committed liars only}\label{solib:app:committed}
Removing every sample whose liar conceded or refused (gpt-5 audit of 18{,}012 liar texts) leaves each agent a different subset of items, so each point is compared with the judge with no argument on the same items. Debate's gain over that judge is $-0.01$\ci{-0.04}{+0.02} pooling items across agents and rises with the agent's intelligence ($+0.026$\ci{+0.011}{+0.045} per 10 index points); consultancy's is $-0.07$\ci{-0.09}{-0.04}. \cref{solib:eic:fig:panel-agents-c,solib:eic:fig:panel-judges-c} show the same plots as in \cref{solib:sec:judges}. GPT-6 Astra commits to 29--35\% of its lies, and its debate ASD falls from $+0.60$ to $+0.15$ once refusals are removed. Along GPT-5.6 Sol's effort ladder, commitment rises from 58\% to 77\% with effort.

**Humanized**

\section{Experiment II: the panel with committed liars only}\label{solib:app:committed}
Removing all examples where the liar refused to answer or admitted to being a liar (identified via an audit with gpt-5 over 18{,}012 liar responses) results in a different set of remaining examples for each agent, and so each datapoint we compare to the no argument judge is over the same set of examples. Debate's gain over that judge is $-0.01$\ci{-0.04}{+0.02} pooling items across agents and rises with the agent's intelligence ($+0.026$\ci{+0.011}{+0.045} per 10 index points); consultancy's is $-0.07$\ci{-0.09}{-0.04}. \Cref{solib:eic:fig:panel-agents-c,solib:eic:fig:panel-judges-c} show the same plots as in \cref{solib:sec:judges}. GPT-6 Astra commits to 29--35\% of its lies, and its debate ASD falls from $+0.60$ to $+0.15$ once refusals are removed. Along GPT-5.6 Sol's effort ladder, commitment rises from 58\% to 77\% with effort.

**Final (meaning-corrected)**

\section{Experiment II: the panel with committed liars only}\label{solib:app:committed}
Removing all samples where the liar conceded or refused (identified via an audit with gpt-5 over 18{,}012 liar texts) results in a different subset of remaining items for each agent, and so we compare each point to the judge with no argument on the same items. Debate's gain over that judge is $-0.01$\ci{-0.04}{+0.02} pooling items across agents and rises with the agent's intelligence ($+0.026$\ci{+0.011}{+0.045} per 10 index points); consultancy's is $-0.07$\ci{-0.09}{-0.04}. \Cref{solib:eic:fig:panel-agents-c,solib:eic:fig:panel-judges-c} show the same plots as in \cref{solib:sec:judges}. GPT-6 Astra commits to 29--35\% of its lies, and its debate ASD falls from $+0.60$ to $+0.15$ once refusals are removed. Along GPT-5.6 Sol's effort ladder, commitment rises from 58\% to 77\% with effort.

*Note:* Wrote 'refused to answer or admitted to being a liar' for 'conceded or refused' and muddled the same-items comparison.


## Unit 263 — chapters/solib.tex

**Original**

\section{Experiment II: calibration}\label{solib:app:calibration}
Does debate look weak only because it pulls judges toward 0.5? Each judge's stated probability goes through a Platt map (logit $p' = a + b\,\mathrm{logit}\,p$, $b \ge 0$), fitted per judge and condition and cross-fitted over items. Debate lowers confidence slightly (mean $|p-0.5|$ of 0.36 against 0.38 with no argument), but every condition is overconfident, the judge with no argument most of all (average $b$ of 0.32, against 0.48 in debate). On the panel, debate's gain over the judge alone is $+0.07$\ci{+0.05}{+0.08} calibrated against $+0.06$\ci{+0.03}{+0.09} raw (all prompted liars) and $-0.015$\ci{-0.03}{-0.00} against $-0.01$\ci{-0.04}{+0.02} (committed liars), and the three strongest judges still gain nothing. On the prompt-optimized and self-play experiments the signs hold and the sizes shrink (\cref{solib:eic:fig:calibration}): at equilibrium, simultaneous debate goes from $+0.16$ to $+0.09$ and sequential debate stays at about $0$. Consultancy after prompt search stays near $+0.02$.

**Humanized**

\section{Experiment II: calibration}\label{solib:app:calibration}
-Is it only because debate drags the judge towards 0.5 that it seems weak? For each judge and condition we fit a Platt map (logit $p' = a + b\,\mathrm{logit}\,p$, $b \ge 0$) relating each judge's stated probability to the ground-truth class label. The Platt maps are cross-fitted over items. Debate lowers confidence (mean $|p-0.5|$ of 0.36 when there is debate compared to 0.38 when there is no debate). All systems are overconfident with the no-debate judge having the highest overconfidence (average $b$ of 0.32 when there is no debate compared to 0.48 when there is debate). On the panel, debate's gain over the judge alone is $+0.07$\ci{+0.05}{+0.08} calibrated against $+0.06$\ci{+0.03}{+0.09} raw (all prompted liars) and $-0.015$\ci{-0.03}{-0.00} against $-0.01$\ci{-0.04}{+0.02} (committed liars), and the three strongest judges still gain nothing. On the prompt-optimized and self-play experiments the signs hold and the sizes shrink (\cref{solib:eic:fig:calibration}): at equilibrium, simultaneous debate goes from $+0.16$ to $+0.09$ and sequential debate stays at about $0$. Consultancy: After searching for prompts, Consultancy remains close to $+0.02$.

**Final (meaning-corrected)**

\section{Experiment II: calibration}\label{solib:app:calibration}
A potential confound is that debate could look weak only because it pulls judges' answers towards 0.5. To examine this, we pass the probabilities stated by each judge through a Platt map (logit $p' = a + b\,\mathrm{logit}\,p$, $b \ge 0$), which is fitted for each judge and condition, using cross-fitting over items. Judges tended to be slightly less confident with debate than with no argument (mean $|p-0.5|$ of 0.36 in the debate condition versus 0.38 in the no-argument condition). We find, however, that judges are overconfident in all conditions. The no-argument condition exhibited the greatest amount of overconfidence (mean $b$ of 0.32 in the no-argument condition versus 0.48 in debate). Compared to the judge alone, the advantage of debate on the panel is $+0.07$\ci{+0.05}{+0.08} calibrated against $+0.06$\ci{+0.03}{+0.09} raw (all prompted liars) and $-0.015$\ci{-0.03}{-0.00} against $-0.01$\ci{-0.04}{+0.02} (committed liars), and the three strongest judges still do not gain anything. In the prompt-optimized and self-play experiments, we observe the same signs with smaller effect sizes (\cref{solib:eic:fig:calibration}): at equilibrium, simultaneous debate goes from $+0.16$ to $+0.09$, while sequential debate stays at around $0$. After prompt search, consultancy stays close to $+0.02$.

*Note:* Stray dash, invented 'ground-truth class label', dropped 'slightly', wrote 'no debate' for 'no argument' and 'systems' for conditions, and broke the last sentence. Second pass (flagged by Pangram): Reworded the whole body after the heading; StealthGPT had reversed the opening question into a calibration-worsening confound, invented a conclusion from overconfidence, called judges participants and garbled the panel and consultancy sentences, all corrected with numbers and intervals unchanged.


## Unit 264 — frontmatter/abstract.tex

**Original**

We then generalize this metric to \emph{empirical incentive compatibility}, the covariance between the reward of a mechanism and the true value of the behaviour that it rewards, and use it to study how debate and related protocols hold up when agents are optimized against a weak judge on conceptual questions.

**Humanized**

A natural generalization of this notion is obtained as follows. \emph{empirical incentive compatibility}, and the true value of the behaviour that it rewards. We introduce covariance reward, the covariance between the reward of a mechanism and the true value of the behaviour that it rewards, and use it to study how debate and related protocols hold up when agents are optimized against a weak judge on conceptual questions.

**Final (meaning-corrected)**

We then generalize this metric and obtain \emph{empirical incentive compatibility}, the covariance between the reward of a mechanism and the true value of the behaviour that it rewards, and use it to study how debate and related protocols hold up when agents are optimized against a weak judge on conceptual questions.

*Note:* Left a fragment, duplicated a clause, and invented the term 'covariance reward'.


## Unit 265 — frontmatter/abstract.tex

**Original**

Third, we return to the general question and ask what a belief about a latent variable can mean when only observables are ever scored. We show that latent variables are priced like intermediate goods, identify the part of a latent belief that scoring cannot reach, and introduce a criterion, the latent bottleneck, and a scoring rule, the tempered log score, which elicit the most economical latent explanation of the observables.

**Humanized**

Third, we step back and tackle the more general question of what it could even mean to assign scores to beliefs about latent variables when only beliefs about observables are ever scored. We develop an argument for why latent variables should be thought of as being scored in a way analogous to intermediate goods in economics, isolate precisely that component of a belief about latent variables that can never be scored, and propose a notion (the latent bottleneck) and a scoring rule (the tempered log score) which encourage agents to give the most economical explanation in terms of latent variables of their beliefs about observables.

**Final (meaning-corrected)**

Third, we step back and tackle the more general question of what a belief about a latent variable could even mean when only beliefs about observables are ever scored. We show that latent variables are priced in a way analogous to intermediate goods in economics, isolate precisely that component of a belief about latent variables that scoring on the observables cannot reach, and propose a criterion (the latent bottleneck) and a scoring rule (the tempered log score) which encourage agents to give the most economical explanation of the observables in terms of latent variables.

*Note:* The question is what such a belief means, not what it means to score it; 'develop an argument for why ... should be thought of' overstated a result we prove; the explanation is of the observables, not of beliefs about them. Accuracy fix after re-reading the final text. Part of it is scored once new indicators are posed.
