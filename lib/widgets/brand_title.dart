import 'package:flutter/material.dart';

class GlossaryLogo extends StatelessWidget {
  const GlossaryLogo({super.key, required this.size});

  final double size;

  @override
  Widget build(BuildContext context) {
    return Image.asset(
      'assets/branding/glossary_logo.png',
      width: size * 176 / 232,
      height: size,
      fit: BoxFit.contain,
      excludeFromSemantics: true,
    );
  }
}

class BrandTitle extends StatelessWidget {
  const BrandTitle({super.key});

  @override
  Widget build(BuildContext context) {
    return const Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        GlossaryLogo(size: 22.4),
        SizedBox(width: 9),
        Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'NETZWERK NEU',
              style: TextStyle(fontSize: 9, fontWeight: FontWeight.w800),
            ),
            Text(
              'Glossary',
              style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900),
            ),
          ],
        ),
      ],
    );
  }
}

class LoadingBrand extends StatelessWidget {
  const LoadingBrand({super.key});

  @override
  Widget build(BuildContext context) {
    return const GlossaryLogo(size: 40.6);
  }
}
