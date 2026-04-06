# Question: Composite design pattern
**Paper**: P1
**Module**: Object-Oriented Programming
**Topic ID**: java_composite_pattern
**Date**: 2026-04-05 15:00
**Score**: 0.4

## Question
A graphics application has individual shapes (Circle, Rectangle) and groups of shapes that can contain other shapes or groups. Explain how you would structure this using the Composite pattern — what is the component interface, what are the leaf and composite classes, and why is it useful to treat individual shapes and groups uniformly? What problem would arise if you tried to solve this without a common interface?

## Student Answer
The composite pattern refers to treating multiple different primitives and an object made up of primitives as the same. In this case, we would have a Java object class, or let's call it a Shape class. This Shape class is what gets passed, or a list of these Shapes is what gets passed to the renderer. A Shape can be made up of several primitives, so we might store an array of primitives within a Shape. We can define separate Circle and Rectangle classes which are subtypes of a Primitive class. So Shape is the composite class and Circle, Rectangle are the leaf classes.

What would the Primitive class be in this case?

It's useful to treat individual shapes and groups of shapes uniformly because this number one reduces code duplication because the rendering to render a group of shapes or a single shape is likely going to be similar. If we try to solve this without a common interface, i.e. implement a different rendering algorithm for individual shapes and a group of shapes, then we could run into consistency issues. For example, a single individual circle might be rendered differently than a group of a single circle.

## Model Answer
The Composite pattern has three roles:

1. Component interface (Shape): declares operations common to both simple and complex objects, e.g., draw(), move(), getBounds().
2. Leaf classes (Circle, Rectangle): implement Shape directly. They have no children.
3. Composite class (ShapeGroup): also implements Shape, but internally holds a List<Shape> of children. Its draw() method iterates over children and calls draw() on each — which may themselves be leaves or further composites, forming a tree.

The key insight is that both leaves and composites implement the same interface. A client calling shape.draw() doesn't know or care whether it's a single circle or a nested group of 50 shapes — the composite delegates recursively.

Without a common interface, every piece of client code would need if (shape instanceof Group) ... else if (shape instanceof Circle) ... checks. Adding a new shape type would require updating every such check, violating the open-closed principle. The Composite pattern eliminates this by making the tree structure transparent to the client through polymorphism.

## Result: PARTIAL

**Score**: 0.4

## Feedback
Correctly identified the core principle — treating individual objects and compositions of objects uniformly. The point about consistency (a single circle rendering the same whether alone or in a group) shows understanding of the motivation.

The class hierarchy is muddled. Shape was identified as the composite and Primitive as a separate class — but in the Composite pattern, the component interface (Shape) is what both leaves and composites implement. There's no separate Primitive class. The correct structure: Shape (interface) ← Circle, Rectangle (leaves) and ShapeGroup (composite, holds List<Shape>). The composite class is the group, not the thing being grouped. The key benefit isn't just "reducing code duplication" — it's that clients interact with one interface polymorphically without needing to know whether they have a leaf or composite, enabling recursive tree structures.

## Student Questions
> What would the Primitive class be in this case?

There wouldn't be one — that's where the confusion lies. In the Composite pattern, the component interface (Shape) is the common type for both leaves and composites. Circle and Rectangle implement Shape directly as leaf classes. There's no need for an intermediate Primitive class. The whole point is that the composite (ShapeGroup) and the leaves (Circle, Rectangle) all share the same Shape interface.
