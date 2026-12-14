---
layout: post
title: "Developing Extensions and Integrations with AI: How to Get It Right"
draft: true
categories:
  - modeling
tags:
  - obeo
  - ai
  - capella
  - sirius-web
permalink: /modeling/developing-extensions-and-integrations-with-ai-how-to-get-it-right/
translation_fr: /modeling/developper-des-extensions-et-des-integrations-avec-lia-comment-sy-prendre/
excerpt: "Discover how to combine AI-assisted development and Obeo's expertise to build reliable, maintainable extensions and integrations for modeling tools."
---

Over the past year, I have contributed to a number of [open-source](https://www.obeosoft.com/en/company/open-source/) projects that I use in my daily life, including some built on technical ecosystems I was not particularly familiar with. What struck me was how significantly the barrier to contributing had dropped.

“Everything is possible”, yes indeed, but getting familiar with a codebase, understanding its architecture and the project’s current plans, setting up a development environment and figuring out how to implement a feature used to represent a significant undertaking. Quite often, more than I was willing to invest for a relatively small improvement.

**AI agents are fundamentally changing that equation**.

<figure>
  <a href="{{ site.url }}/images/blog/2026/ai-extensions/ai-assisted-code-developer.png">
    <img src="{{ site.url }}/images/blog/2026/ai-extensions/ai-assisted-code-developer.png" alt="AI-assisted code developer">
  </a>
</figure>

One of the original promises of open-source software is that anyone can make it their own. If something does not quite fit your needs, you have the freedom to adapt the code. **I feel that this promise has never been more real.**

At the same time, I find myself on the other side of this transformation. Leading a company involved in developing and maintaining several open-source technologies requiring a fairly high level of expertise, I must admit that I am not particularly looking forward to a flood of AI-generated *pull requests*!

And this is not necessarily a question of the quality of these contributions. Even a very good contribution requires time and attention from experienced maintainers.

Does it fit with the overall architecture? Is it consistent with the direction in which we want the project to evolve? What are its implications for other users? Are we prepared to maintain it over the coming years?

While AI is significantly reducing the cost of producing code, the cost of making these decisions is not decreasing at the same pace.

## New opportunities to extend our modeling technologies

At Obeo, extensibility has always been central to what we build. Whether you use [Capella](https://mbse-capella.org/) or [SysON](https://mbse-syson.org/) for model-based systems engineering, [Obeo SmartEA](https://www.obeosoft.com/en/products/smartea/) for enterprise architecture, or [Sirius](https://eclipse.dev/sirius/sirius-web.html) to build your own domain-specific modeling applications, adapting these technologies to your specific engineering practices is very much part of their purpose.

AI makes this even more interesting. Integrations that were previously too costly to justify, extensions that remained on a wish list for years, or ideas that were never explored because of a lack of development resources are now within reach.

We are living through this ourselves at Obeo. Over the past year, we have been gradually integrating AI into our engineering practices and adapting the way we work accordingly.

We have seen agents propose genuinely good implementations. Yet, when reviewing the code, we regularly identify things that we would do differently.

And that distinction matters: **getting something to work and developing something you are prepared to own and maintain for years are two quite different objectives**.

## Where things can go wrong

Source code, documentation, tests and publicly available examples provide AI agents with a considerable amount of knowledge about our technologies. But they do not necessarily capture everything we have learned over the years developing these technologies and deploying them in industrial environments.

<figure>
  <a href="{{ site.url }}/images/blog/2026/ai-extensions/resources-available-to-ai.png">
    <img src="{{ site.url }}/images/blog/2026/ai-extensions/resources-available-to-ai.png" alt="Resources available to AI">
  </a>
</figure>

There are several areas where this makes a significant difference.

### Understanding what the platform already offers

We have seen agents identify exactly the right mechanism to address a requirement. We have also seen them go surprisingly far in the wrong direction, implementing something that the platform already provides or building a complex solution where a much simpler one exists.

With AI, it is remarkably easy to produce a substantial amount of code before realizing that none of it was actually needed.

When starting an extension or integration project, I would spend some time exploring the capabilities of the platform and challenging the proposed technical approach before committing to an implementation.

### Making choices that hold up over time

Not all the APIs that an agent discovers in a codebase are intended to be used by extensions. Some are internal implementation details that we expect to change as the technology evolves.

An implementation relying on these APIs might work perfectly today. The difficulties will arise when upgrading to a new version of the underlying technology. Knowing which extension mechanisms are supported can save a considerable amount of effort over the lifetime of a project.

### Moving from a prototype to industrial usage

An implementation that traverses an entire model whenever an operation is performed might work perfectly in a demonstration. With hundreds of thousands of model elements, the story can be very different.

AI can certainly help address these challenges, but it needs to be provided with the relevant context, representative models, realistic usage scenarios and appropriate validation mechanisms.

## The changing economics of software quality

There is another aspect of AI-assisted development that I find particularly interesting and that, in my opinion, deserves more attention.

We have always known the value of good test coverage, automated quality checks, comprehensive documentation and explicit architectural guidelines.

But putting all these mechanisms in place has a cost. As an engineering organization, you constantly have to make trade-offs between investing in them and delivering new capabilities. Sometimes the return on investment was difficult to justify.

AI is changing both sides of that equation.

**First, the cost of establishing these mechanisms is going down significantly**. Developing additional tests, setting up automated checks or improving documentation requires considerably less effort than it used to.

**Second, the value of these investments is increasing**. AI agents can systematically leverage documented practices, execute automated checks and use the feedback to correct their implementations before a developer even reviews them.

When we identify a recurring issue during code reviews, it is worth asking ourselves whether we could turn that piece of engineering knowledge into an automated check, a test or explicit guidance. This creates an interesting feedback loop: our expertise makes agents more effective, and working with agents encourages us to better capture that expertise.

Coming back to my concern about open-source contributions, I see these investments as part of the answer. As technology providers, we have a responsibility to make our technologies easier to understand and extend, both for developers and their agents. By making our engineering practices explicit and automating their validation, we can focus more of our attention on the decisions that genuinely require our expertise. This should ultimately allow us to welcome more contributions, not fewer.

Ultimately, when we deliver software to our customers, the fact that AI contributed to its development does not change our responsibility for its quality.

## Getting more out of AI with Obeo’s expertise

I expect a new segment of users will develop their own extensions and integrations using AI. Smaller organizations with fewer regulatory constraints, for instance. I see that as a very positive development, as it means broader adoption and a lower barrier to crossing the chasm, hence more potential customers.

It will certainly change the nature of some of the services we provide. In some cases, our customers will be able to implement themselves what they would previously have asked us to develop. In others, our teams will be able to deliver considerably more ambitious solutions.

At Obeo, our product developers know the rationale behind architectural decisions, the intended use of extension mechanisms and the direction in which our technologies are evolving. Our consultants complement this knowledge with years of experience addressing specific engineering challenges in industrial environments.

Combining this expertise with AI-assisted development opens up several ways we can help you:

- **Before starting development**: explore the feasibility of your project, identify existing capabilities and establish the most appropriate technical approach.
- **If you already have a working prototype**: review your implementation, assess its architectural choices and identify potential issues before deploying it more widely.
- **If your team is developing its own extensions with AI**: benefit from ongoing technical guidance, platform-specific expertise and targeted reviews, helping your team make the right engineering decisions while retaining ownership of the development.
- **If you have an ambitious development project**: leverage our engineering teams, their expertise and their own use of AI to design, implement and deliver your solution.
- **If you are maintaining existing extensions**: help you modernize them, manage their technical debt and prepare for future versions of the underlying technologies.

<figure>
  <a href="{{ site.url }}/images/blog/2026/ai-extensions/development-process-with-ai-and-obeo.png">
    <img src="{{ site.url }}/images/blog/2026/ai-extensions/development-process-with-ai-and-obeo.png" alt="Development process with AI and Obeo">
  </a>
</figure>

You do not necessarily need to outsource your development to benefit from our expertise. **A few expert sessions at the right moment in a project can make a significant difference to what your team can achieve afterwards**.

## What would you like to build?

Perhaps there is an integration you have wanted to develop for years, a specific modeling capability you would like to introduce, or an AI-generated prototype you are wondering how to turn into a sustainable industrial solution. Now might be a particularly good time to revisit some of these ideas.

If you are exploring an extension or integration involving Capella, SysON, Sirius or Obeo SmartEA, [get in touch with us](https://www.obeosoft.com/en/contact/)**, even if your project is still at the experimental stage**. We would be interested in understanding what you are trying to achieve and exploring how we can help.
